tell application "Calendar"
    set myCals to every calendar
    repeat with i from 1 to count myCals
        set thisCal to item i of myCals
        try
            set calName to name of thisCal
            set evList to every event of thisCal
            repeat with j from (count evList) down to 1
                try
                    set thisEvent to item j of evList
                    set evtSummary to summary of thisEvent
                    if evtSummary contains "Japan" then delete thisEvent
                    if evtSummary contains "Tokyo" then delete thisEvent
                    if evtSummary contains "Kyoto" then delete thisEvent
                    if evtSummary contains "Fuji" then delete thisEvent
                    if evtSummary contains "HX608" then delete thisEvent
                    if evtSummary contains "HX605" then delete thisEvent
                    if evtSummary contains "Shibuya" then delete thisEvent
                    if evtSummary contains "Asakusa" then delete thisEvent
                    if evtSummary contains "Meiji" then delete thisEvent
                    if evtSummary contains "Narita" then delete thisEvent
                    if evtSummary contains "Shinjuku" then delete thisEvent
                end try
            end repeat
        end try
    end repeat
    commit
end tell
