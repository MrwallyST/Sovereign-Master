import re

with open('pro-journal.html', 'r') as f:
    content = f.read()

# I need to fix calculateStreak in DataStore to correctly count consecutive days
target = '''            calculateStreak() {
                // Get unique dates of live trades (no ghosts), sorted descending
                const dates = [...new Set(this.trades.filter(t => !t.ghost).map(t => t.date))].sort().reverse();
                if (dates.length === 0) return 0;

                const today = new Date();
                // Set to start of day for accurate day-to-day comparison
                today.setHours(0,0,0,0);

                let currentStreak = 0;
                let checkDate = new Date(today);

                // Allow skipping today if they haven't logged yet, start checking from yesterday
                const lastLogDate = new Date(dates[0]);
                lastLogDate.setHours(0,0,0,0);
                const diffTime = Math.abs(today - lastLogDate);
                const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

                if (diffDays > 1) {
                    // Streak broken (more than 1 day difference from today)
                    return 0;
                }

                if (diffDays === 1) {
                    // Start checking from yesterday
                    checkDate.setDate(checkDate.getDate() - 1);
                }

                for (let i = 0; i < dates.length; i++) {
                    const logDate = new Date(dates[i]);
                    logDate.setHours(0,0,0,0);

                    if (logDate.getTime() === checkDate.getTime()) {
                        currentStreak++;
                        checkDate.setDate(checkDate.getDate() - 1);
                    } else if (logDate.getTime() > checkDate.getTime()) {
                        // Skip extra entries on the same day if any somehow slipped through the Set
                        continue;
                    } else {
                        // Gap found, streak broken
                        break;
                    }
                }

                return currentStreak;
            },'''

replacement = '''            calculateStreak() {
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
            },'''

if target in content:
    content = content.replace(target, replacement)
else:
    print("Target streak fix not found.")

with open('pro-journal.html', 'w') as f:
    f.write(content)
