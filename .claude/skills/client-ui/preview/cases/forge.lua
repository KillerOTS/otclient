-- Exaltation Forge, all tabs. Fake every value getColor() compares: one failing
-- binding stops all later bindings from updating.
g_game.enableFeature(GameForgeConvergence)
local F = modules.game_forge.ForgeController
F.currentTab = 'conversion' -- the tab the game opens on; Fusion must survive being switched to
F.rawCurrentGold, F.rawPrice, F.currentDust = 4000, 0, 1105
F.currentGold, F.formattedPrice = '1,234,567,890', '???'
F.currentSlivers, F.currentExaltedCores = 88, 12
F.fusion.refreshLabels()
F:loadHtml('game_forge.html')

local tabs = { 'Fusion', 'Transfer', 'Conversion' }
local i = 0
function forgeStep()
    i = i + 1
    if not tabs[i] then return g_app.exit() end
    F['toggle' .. tabs[i] .. 'Menu'](F)
    FORGE_EV = scheduleEvent(function()
        if i == 1 then dumpTree(F.ui:querySelectorAll('.fusion-buttons-container')[1]) end
        shoot(F.ui, 'forge_' .. tabs[i]:lower() .. '.png', forgeStep)
    end, 700)
end
FORGE_START = scheduleEvent(forgeStep, 500)
