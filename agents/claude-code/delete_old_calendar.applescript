tell application "Calendar"
    set calList to every calendar
    repeat with cal in calList
        try
            set evList to every event of cal
            repeat with i from (count evList) down to 1
                try
                    set ev to item i of evList
                    set evSummary to summary of ev
                    if evSummary contains "Japan" or evSummary contains "Tokyo" or evSummary contains "Kyoto" or evSummary contains "Fuji" or evSummary contains "HX608" or evSummary contains "HX605" then
                        delete ev
                    end if
                end try
            end repeat
        end try
    end repeat
    commit
end tell
