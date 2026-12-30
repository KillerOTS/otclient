-- Preview harness (see preview.sh). Copied into the throwaway client only.
g_sounds.disableAudio()
g_window.move({ x = 6000, y = 6000 }) -- off-screen, still renders

function dumpTree(w, d)
    d = d or 0
    if not w:isVisible() then return end
    local r = w:getRect()
    g_logger.info(string.format('DUMP %s%s#%s [%d,%d %dx%d] margin=%d,%d,%d,%d padding=%d,%d,%d,%d text=%q',
        string.rep('  ', d), w:getStyleName(), w:getId(), r.x, r.y, r.width, r.height,
        w:getMarginTop(), w:getMarginRight(), w:getMarginBottom(), w:getMarginLeft(),
        w:getPaddingTop(), w:getPaddingRight(), w:getPaddingBottom(), w:getPaddingLeft(), w:getText()))
    for _, c in ipairs(w:getChildren()) do dumpTree(c, d + 1) end
end

-- shoot(widget, 'name.png', next): shows only `widget`, writes user/name.png, then calls next.
function shoot(widget, file, next)
    for _, c in ipairs(g_ui.getRootWidget():getChildren()) do c:hide() end
    widget:show()
    widget:raise()
    PREVIEW_EV = scheduleEvent(function()
        g_app.doScreenshot(file)
        PREVIEW_EV = scheduleEvent(next or function() g_app.exit() end, 300)
    end, 200)
end

PREVIEW_START = scheduleEvent(function()
    local ok, err = pcall(dofile, '/case.lua')
    if not ok then g_logger.error('CASE ' .. tostring(err)) end
end, 1500)
PREVIEW_LIMIT = scheduleEvent(function() g_app.exit() end, 20000)
