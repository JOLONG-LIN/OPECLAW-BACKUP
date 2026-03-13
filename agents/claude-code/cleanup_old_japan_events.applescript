#!/usr/bin/osascript

tell application "Calendar"
    -- 遍历所有日历
    set calList to every calendar
    repeat with cal in calList
        set calName to name of cal
        -- 跳过我们新建的正确日历
        if calName is "日本旅行 2026" then
            -- 保留这个日历
        else
            -- 删除其他日历中的日本相关事件
            set evList to every event of cal
            set i to count evList
            repeat while i > 0
                try
                    set thisEvent to item i of evList
                    set s to summary of thisEvent
                    -- 检查是否包含日本相关关键词
                    if s contains "Japan" or s contains "Tokyo" or s contains "Kyoto" or s contains "Fuji" or s contains "Narita" or s contains "Shibuya" or s contains "Asakusa" or s contains "Meiji" or s contains "Shinjuku" or s contains "Kawaguchi" or s contains "Hakone" or s contains "HX608" or s contains "HX605" or s contains "日本" or s contains "东京" or s contains "京都" or s contains "成田" or s contains "富士山" or s contains "涩谷" or s contains "浅草" or s contains "明治" or s contains "新宿" or s contains "河口湖" or s contains "箱根" or s contains "晴空塔" or s contains "银座" or s contains "皇居" or s contains "原宿" or s contains "竹下" or s contains "忍野" or s contains "御殿场" or s contains "清水寺" or s contains "伏见" or s contains "鸟居" or s contains "新干线" or s contains "涩谷 SKY" or s contains "五合目" then
                        delete thisEvent
                    end if
                end try
                set i to i - 1
            end repeat
        end if
    end repeat
end tell
