-- Threat button next to the inventory and its level list. Shots: user/t1..t5.png
local button = modules.game_inventory.getThreatButton()
local on = button:getParent()
local inv = on:getParent()
for _, id in ipairs({ 'whiteDoveBox', 'whiteHandBox', 'yellowHandBox', 'redFistBox', 'expert', 'attack', 'balanced', 'defense' }) do
    on[id]:hide() -- as on KillerOTS, see onGameStart in inventory.lua
end
local root = g_ui.getRootWidget()
local inPz = false
FAKE_PLAYER = { hasState = function() return inPz end }
g_game.getLocalPlayer = function() return FAKE_PLAYER end

local side = g_ui.createWidget('UIWidget', root)
side:setImageSource('/images/ui/panel_side')
side:setSize({ width = 176, height = 400 })
side:setPosition({ x = root:getWidth() - 176, y = 20 })
inv:setParent(side)
inv:breakAnchors()
inv:setSize({ width = 176, height = 162 })
inv:setPosition({ x = root:getWidth() - 176, y = 24 })

local multipliers = '1.00,1.10,1.20,1.35,1.50,1.75,2.00,2.40,2.90,3.50,4.25'
-- current, unlocked, party level, in protection zone
local cases = { { 0, 0, 0, true }, { 3, 5, 3, true }, { 5, 10, 5, false }, { 8, 10, 10, false }, { 10, 10, 10, true } }
local i = 0
function threatStep()
    i = i + 1
    local c = cases[i]
    if not c then return g_app.exit() end
    if THREAT_MENU then THREAT_MENU:destroy() end
    inPz = c[4]
    ProtocolGame.onExtendedOpcode(nil, 110, ('state;%d;%d;%d;10;1;%s'):format(c[1], c[2], c[3], multipliers))
    modules.game_threat.showMenu(button)
    local menu = root:getLastChild()
    THREAT_MENU = menu
    for _, w in ipairs(root:getChildren()) do
        if w ~= side and w ~= menu then w:hide() end
    end
    side:show()
    if i == 4 then dumpTree(button) dumpTree(menu) end
    THREAT_EV = scheduleEvent(function()
        g_app.doScreenshot('t' .. i .. '.png')
        THREAT_EV = scheduleEvent(threatStep, 200)
    end, 200)
end
THREAT_START = scheduleEvent(threatStep, 300)
