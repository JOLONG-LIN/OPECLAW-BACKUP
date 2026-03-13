#!/usr/bin/osascript

tell application "Calendar"
    set targetCal to calendar "日本旅行 2026"
    
    tell targetCal
        -- ==================== Day 1 - 5/1 香港→东京 ====================
        make new event with properties {summary:"✈️ HX608 香港→成田", start date:date "2026年5月1日 上午9:10", end date:date "2026年5月1日 下午2:55", description:"香港国际机场→东京成田机场\n⚠️ 提前 2 小时到达机场办理值机", location:"香港国际机场"}
        
        make new event with properties {summary:"🚃 成田机场→东京市区", start date:date "2026年5月1日 下午4:00", end date:date "2026年5月1日 下午5:30", description:"成田特快 N'EX 或 京成 Skyliner\n约 60-90 分钟，3,070 日元", location:"成田机场"}
        
        make new event with properties {summary:"🏨 酒店入住", start date:date "2026年5月1日 下午6:00", end date:date "2026年5月1日 下午7:00", description:"建议区域：新宿/涩谷/上野\n推荐：新宿格拉斯丽酒店", location:"东京酒店"}
        
        make new event with properties {summary:"🍜 晚餐：新宿", start date:date "2026年5月1日 下午7:30", end date:date "2026年5月1日 下午9:00", description:"推荐：不动茶屋的馎飥麵\n或新宿拉面街", location:"新宿"}
        
        make new event with properties {summary:"🌃 涩谷 SKY 观景台", start date:date "2026年5月1日 下午9:00", end date:date "2026年5月1日 下午10:30", description:"⚠️ 需提前预约！\n门票约 1800 日元", location:"SHIBUYA SKY"}
        
        -- ==================== Day 2 - 5/2 富士山一日游 ====================
        make new event with properties {summary:"🚌 富士山一日游集合", start date:date "2026年5月2日 上午7:30", end date:date "2026年5月2日 上午8:00", description:"⚠️ 提前飞猪/淘宝预订\n约 230-300 元/人，9 人小团", location:"新宿站"}
        
        make new event with properties {summary:"🗻 河口湖", start date:date "2026年5月2日 上午10:00", end date:date "2026年5月2日 上午11:00", description:"远眺富士山，拍照打卡", location:"河口湖"}
        
        make new event with properties {summary:"💧 忍野八海", start date:date "2026年5月2日 上午11:30", end date:date "2026年5月2日 下午12:30", description:"清澈的涌水池", location:"忍野八海"}
        
        make new event with properties {summary:"🏞️ 山中湖", start date:date "2026年5月2日 下午1:00", end date:date "2026年5月2日 下午2:00", description:"富士五湖之一", location:"山中湖"}
        
        make new event with properties {summary:"🛍️ 奥特莱斯购物", start date:date "2026年5月2日 下午3:00", end date:date "2026年5月2日 下午5:00", description:"可买富士山限定商品", location:"御殿场奥特莱斯"}
        
        -- ==================== Day 3 - 5/3 京都一日游 ====================
        make new event with properties {summary:"🚃 前往东京站", start date:date "2026年5月3日 上午7:00", end date:date "2026年5月3日 上午7:30", description:"JR 山手线前往东京站", location:"东京站"}
        
        make new event with properties {summary:"🚄 新干线：东京→京都", start date:date "2026年5月3日 上午8:00", end date:date "2026年5月3日 上午10:30", description:"购买自由席票\n约 2 小时 30 分钟，13,320 日元", location:"东京站"}
        
        make new event with properties {summary:"⛩️ 伏见稻荷大社", start date:date "2026年5月3日 上午11:00", end date:date "2026年5月3日 下午1:00", description:"千本鸟居打卡\n京都站→JR 稻荷站，步行 5 分钟", location:"伏见稻荷大社"}
        
        make new event with properties {summary:"🍵 午餐：清水寺周边", start date:date "2026年5月3日 下午1:00", end date:date "2026年5月3日 下午2:00", description:"推荐：汤豆腐、抹茶甜品", location:"清水寺周边"}
        
        make new event with properties {summary:"🏯 清水寺 + 二年坂三年坂", start date:date "2026年5月3日 下午2:00", end date:date "2026年5月3日 下午4:00", description:"老街散步\nJR 京都站→JR 清水五条站→步行 20 分钟", location:"清水寺"}
        
        make new event with properties {summary:"🏛️ 金阁寺", start date:date "2026年5月3日 下午4:30", end date:date "2026年5月3日 下午5:30", description:"巴士 206 号→金阁寺道（约 40 分钟）", location:"金阁寺"}
        
        make new event with properties {summary:"🚄 新干线：京都→东京", start date:date "2026年5月3日 下午7:00", end date:date "2026年5月3日 下午9:30", description:"末班约 21:30", location:"京都站"}
        
        -- ==================== Day 4 - 5/4 东京自由行 ====================
        make new event with properties {summary:"⛩️ 浅草寺 + 雷门", start date:date "2026年5月4日 上午9:00", end date:date "2026年5月4日 上午11:00", description:"仲见世商店街（买伴手礼）、求签\n地铁银座线/浅草线→浅草站", location:"浅草寺"}
        
        make new event with properties {summary:"🍜 午餐：上野拉面街", start date:date "2026年5月4日 上午11:30", end date:date "2026年5月4日 下午12:30", description:"上野公园 + 午餐\n地铁银座线→上野站", location:"上野"}
        
        make new event with properties {summary:"🎌 秋叶原/银座", start date:date "2026年5月4日 下午1:00", end date:date "2026年5月4日 下午5:00", description:"方案 A（动漫迷）：秋叶原\n方案 B（购物）：银座/表参道", location:"秋叶原/银座"}
        
        make new event with properties {summary:"🛍️ 购物：药妆/电器", start date:date "2026年5月4日 下午5:00", end date:date "2026年5月4日 下午7:00", description:"药妆：Sundrug（满 1 万日元免税 + 折扣）\n电器：Bic Camera（出示优惠券享 7% 折扣）", location:"银座/新宿"}
        
        make new event with properties {summary:"🌃 晚餐：涩谷 + 新宿", start date:date "2026年5月4日 下午7:30", end date:date "2026年5月4日 下午9:30", description:"涩谷十字路口、歌舞伎町、最后购物", location:"涩谷/新宿"}
        
        -- ==================== Day 5 - 5/5 返程 ====================
        make new event with properties {summary:"🛍️ 最后购物", start date:date "2026年5月5日 上午9:00", end date:date "2026年5月5日 上午11:00", description:"酒店附近最后购物\n零食：唐吉诃德（24 小时营业）", location:"新宿"}
        
        make new event with properties {summary:"🏨 酒店退房", start date:date "2026年5月5日 上午11:00", end date:date "2026年5月5日 上午11:30", description:"寄存行李", location:"东京酒店"}
        
        make new event with properties {summary:"🚃 前往成田机场", start date:date "2026年5月5日 上午11:30", end date:date "2026年5月5日 下午1:00", description:"成田特快 N'EX\n约 60 分钟，建议提前 3 小时到达", location:"成田机场"}
        
        make new event with properties {summary:"✈️ HX605 成田→香港", start date:date "2026年5月5日 下午2:50", end date:date "2026年5月5日 下午6:45", description:"东京成田机场→香港国际机场\n⚠️ 提前 2 小时到达机场", location:"成田机场"}
    end tell
end tell
