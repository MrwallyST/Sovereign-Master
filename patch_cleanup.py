import re

with open('pro-journal.html', 'r') as f:
    content = f.read()

# Remove calculateStreak from UI, VoiceLogger, TiltAgent where it was accidentally injected
# Target exactly the blocks where calculateStreak precedes init() but isn't DataStore

# VoiceLogger init
voice_target = '''            calculateStreak() {
                const liveTrades = this.trades.filter(t => !t.ghost && t.date);
                if (liveTrades.length === 0) return 0;

                const dates = [...new Set(liveTrades.map(t => t.date))].sort().reverse();
                if (dates.length === 0) return 0;

                let streak = 0;
                const today = new Date();
                today.setUTCHours(0, 0, 0, 0);

                let checkDate = new Date(today);

                const lastDate = new Date(dates[0]);
                lastDate.setUTCHours(0,0,0,0);

                const timeDiff = today.getTime() - lastDate.getTime();
                const dayDiff = Math.floor(timeDiff / (1000 * 60 * 60 * 24));

                if (dayDiff > 1) {
                    return 0; // Streak broken
                }

                // If the most recent trade is today, start counting from today
                // If the most recent trade is yesterday, start counting from yesterday (allow 1 day grace before breaking)
                if (dayDiff === 0) {
                    // Start from today
                } else if (dayDiff === 1) {
                    checkDate.setUTCDate(checkDate.getUTCDate() - 1);
                }

                for (let i = 0; i < dates.length; i++) {
                    const logDate = new Date(dates[i]);
                    logDate.setUTCHours(0,0,0,0);

                    if (logDate.getTime() === checkDate.getTime()) {
                        streak++;
                        checkDate.setUTCDate(checkDate.getUTCDate() - 1);
                    } else {
                        break;
                    }
                }

                return streak;
            },

            init() {
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;'''

voice_replacement = '''            init() {
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;'''

if voice_target in content:
    content = content.replace(voice_target, voice_replacement)

# UI init
ui_target = '''            calculateStreak() {
                const liveTrades = this.trades.filter(t => !t.ghost && t.date);
                if (liveTrades.length === 0) return 0;

                const dates = [...new Set(liveTrades.map(t => t.date))].sort().reverse();
                if (dates.length === 0) return 0;

                let streak = 0;
                const today = new Date();
                today.setUTCHours(0, 0, 0, 0);

                let checkDate = new Date(today);

                const lastDate = new Date(dates[0]);
                lastDate.setUTCHours(0,0,0,0);

                const timeDiff = today.getTime() - lastDate.getTime();
                const dayDiff = Math.floor(timeDiff / (1000 * 60 * 60 * 24));

                if (dayDiff > 1) {
                    return 0; // Streak broken
                }

                // If the most recent trade is today, start counting from today
                // If the most recent trade is yesterday, start counting from yesterday (allow 1 day grace before breaking)
                if (dayDiff === 0) {
                    // Start from today
                } else if (dayDiff === 1) {
                    checkDate.setUTCDate(checkDate.getUTCDate() - 1);
                }

                for (let i = 0; i < dates.length; i++) {
                    const logDate = new Date(dates[i]);
                    logDate.setUTCHours(0,0,0,0);

                    if (logDate.getTime() === checkDate.getTime()) {
                        streak++;
                        checkDate.setUTCDate(checkDate.getUTCDate() - 1);
                    } else {
                        break;
                    }
                }

                return streak;
            },

            init() {
                DataStore.init();'''

ui_replacement = '''            init() {
                DataStore.init();'''

if ui_target in content:
    content = content.replace(ui_target, ui_replacement)


with open('pro-journal.html', 'w') as f:
    f.write(content)
