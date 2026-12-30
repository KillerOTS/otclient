-- Threat button next to the inventory. Talks to the server over extended opcode 110
-- (data/scripts/creaturescripts/player/threat_opcode.lua on the server):
--   server -> client: "state;<current>;<unlocked>;<effective>;<max>;<inPz 0|1>;<mult0>,<mult1>,..."
--   client -> server: "request" | "set;<level>"
local THREAT_OPCODE = 110

-- Flame colour by level: grey 0, yellow 1-3, orange 4-6, red 7-9, purple 10.
local FLAME_WIDTH, FLAME_HEIGHT = 12, 14

local state = nil

local function setFlame(widget, level)
    local tier = math.min(math.ceil(level / 3), 4)
    widget:setImageClip({ x = tier * FLAME_WIDTH, y = 0, width = FLAME_WIDTH, height = FLAME_HEIGHT })
end

local function getButton()
    local inventory = modules.game_inventory
    return inventory and inventory.getThreatButton and inventory.getThreatButton() or nil
end

local function sendToServer(buffer)
    local protocol = g_game.getProtocolGame()
    if protocol then
        protocol:sendExtendedOpcode(THREAT_OPCODE, buffer)
    end
end

local function isInProtectionZone()
    local player = g_game.getLocalPlayer()
    return player ~= nil and player:hasState(PlayerStates.Pz)
end

local function describe(level)
    local multiplier = state and state.multipliers[level + 1] or nil
    if multiplier then
        return string.format("Threat %d (x%s)", level, multiplier)
    end
    return string.format("Threat %d", level)
end

local function refreshButton()
    local button = getButton()
    if not button then
        return
    end

    if not state then
        button:setText("-")
        setFlame(button.flame, 0)
        button:setTooltip(tr("Threat level"))
        return
    end

    button:setText(tostring(state.current))
    setFlame(button.flame, state.current)
    local tooltip = string.format("Your Threat level: %s\nHighest unlocked: %d", describe(state.current), state.unlocked)
    if state.effective ~= state.current then
        tooltip = tooltip .. string.format("\nYour party plays at %s", describe(state.effective))
    end
    tooltip = tooltip .. "\nClick in a protection zone to change it."
    button:setTooltip(tooltip)
end

local function onExtendedOpcode(protocol, opcode, buffer)
    local fields = buffer:split(";")
    if fields[1] ~= "state" then
        return
    end

    local multipliers = {}
    for value in (fields[7] or ""):gmatch("[^,]+") do
        multipliers[#multipliers + 1] = value
    end

    state = {
        current = tonumber(fields[2]) or 0,
        unlocked = tonumber(fields[3]) or 0,
        effective = tonumber(fields[4]) or 0,
        max = tonumber(fields[5]) or 0,
        multipliers = multipliers
    }
    refreshButton()
end

-- Opens the list of unlocked Threat levels under the button.
function showMenu(button)
    if not state then
        sendToServer("request")
        return
    end

    local inPz = isInProtectionZone()
    local menu = g_ui.createWidget('ThreatMenu')
    menu:setGameMenu(true)

    g_ui.createWidget('ThreatMenuTitle', menu):setText(tr('Threat level'))
    g_ui.createWidget('HorizontalSeparator', menu)

    for level = 0, state.unlocked do
        local selected = level == state.current
        local row = g_ui.createWidget('ThreatMenuRow', menu)
        setFlame(row.flame, level)
        row.name:setText(string.format("Threat %d", level))
        row.multiplier:setText(state.multipliers[level + 1] and "x" .. state.multipliers[level + 1] or "")
        row:setOn(selected)
        row:setEnabled(inPz and not selected)
        if selected then
            row.name:setColor('#ffffff')
            row.multiplier:setColor('#ffffff')
        elseif not inPz then
            row.flame:setOpacity(0.5)
            row.name:setColor('#8a8a8a')
            row.multiplier:setColor('#8a8a8a')
        end
        row.onClick = function()
            menu:destroy()
            sendToServer(string.format("set;%d", level))
        end
    end

    local notes = {}
    if state.effective ~= state.current then
        notes[#notes + 1] = tr('Party plays at Threat %d', state.effective)
    end
    if not inPz then
        notes[#notes + 1] = tr('Only in a protection zone')
    end
    if #notes > 0 then
        g_ui.createWidget('HorizontalSeparator', menu)
        for _, note in ipairs(notes) do
            g_ui.createWidget('ThreatMenuNote', menu):setText(note)
        end
    end

    menu:setWidth(#notes > 0 and 186 or 150)
    local pos = button:getPosition()
    menu:display({ x = pos.x, y = pos.y + button:getHeight() })
end

local function onGameStart()
    state = nil
    refreshButton()
    sendToServer("request")
end

local function onGameEnd()
    state = nil
    refreshButton()
end

function init()
    g_ui.importStyle('game_threat')
    ProtocolGame.registerExtendedOpcode(THREAT_OPCODE, onExtendedOpcode)
    connect(g_game, { onGameStart = onGameStart, onGameEnd = onGameEnd })
    if g_game.isOnline() then
        onGameStart()
    end
end

function terminate()
    disconnect(g_game, { onGameStart = onGameStart, onGameEnd = onGameEnd })
    ProtocolGame.unregisterExtendedOpcode(THREAT_OPCODE, onExtendedOpcode)
    state = nil
end
