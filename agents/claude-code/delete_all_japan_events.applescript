#!/usr/bin/osascript

tell application "Calendar"
    -- 删除"日本旅行 2026"日历中的所有事件
    try
        set targetCal to calendar "日本旅行 2026"
        repeat with ev in every event of targetCal
            delete ev
        end repeat
    end try
    
    -- 删除其他日历中的日本相关事件
    repeat with cal in every calendar
        set calName to name of cal
        if calName is not "日本旅行 2026" then
            repeat with ev in every event of cal
                try
                    set s to summary of ev
                    if s contains "Japan" or s contains "Tokyo" or s contains "Kyoto" or s contains "Fuji" or s contains "Narita" or s contains "Shibuya" or s contains "Asakusa" or s contains "Meiji" or s contains "Shinjuku" or s contains "HX608" or s contains "HX605" or s contains "日本" or s contains "东京" or s contains "京都" or s contains "成田" or s contains "富士山" or s contains "涩谷" or s contains "浅草" or s contains "明治" or s contains "新宿" or s contains "河口湖" or s contains "晴空塔" or s contains "银座" or s contains "皇居" or s contains "原宿" or s contains "清水寺" or s contains "伏见" or s contains "新干线" or s contains "涩谷 SKY" or s contains "五合目" then
                        delete ev
                    end if
                end try
            end repeat
        end if
    end repeat
end tell
