import re

with open('pro-journal.html', 'r') as f:
    content = f.read()

# Add a badge to the header
target1 = '''            <div class="flex flex-col">
                <h2 class="text-xl font-black brand-font italic uppercase tracking-tighter">Command<span
                        class="text-indigo-500">_Terminal</span></h2>
                <div class="flex items-center gap-2 mt-1">
                    <span class="px-2 py-0.5 rounded bg-indigo-500/10 border border-indigo-500/20 text-[8px] text-indigo-400 uppercase tracking-widest font-black">Institutional v120.0</span>
                    <span class="text-[8px] text-zinc-500 font-bold uppercase tracking-widest flex items-center gap-1">🔒 256-Bit Local Encryption</span>
                </div>
            </div>'''
replacement1 = '''            <div class="flex flex-col">
                <h2 class="text-xl font-black brand-font italic uppercase tracking-tighter">Command<span
                        class="text-indigo-500">_Terminal</span></h2>
                <div class="flex flex-wrap items-center gap-2 mt-1">
                    <span class="px-2 py-0.5 rounded bg-indigo-500/10 border border-indigo-500/20 text-[8px] text-indigo-400 uppercase tracking-widest font-black">Institutional v120.0</span>
                    <span class="text-[8px] text-zinc-500 font-bold uppercase tracking-widest flex items-center gap-1">🔒 256-Bit Local Encryption</span>
                    <span id="streak-badge" class="px-2 py-0.5 rounded bg-amber-500/10 border border-amber-500/20 text-[8px] text-amber-400 uppercase tracking-widest font-black hidden">🔥 0 Day Streak</span>
                </div>
            </div>'''

if target1 in content:
    content = content.replace(target1, replacement1)
else:
    print("Target 1 not found.")


# Add calculateStreak to DataStore
target2 = '''            init() {'''
replacement2 = '''            calculateStreak() {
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
            },

            init() {'''

if target2 in content:
    content = content.replace(target2, replacement2)
else:
    print("Target 2 not found.")


# Add updateStreakBadge to UI
target3 = '''            updatePnLHeader() {'''
replacement3 = '''            updateStreakBadge() {
                const badge = document.getElementById('streak-badge');
                if (!badge) return;
                const streak = DataStore.calculateStreak();
                if (streak > 0) {
                    badge.textContent = `🔥 ${streak} Day Streak`;
                    badge.classList.remove('hidden');
                } else {
                    badge.classList.add('hidden');
                }
            },

            updatePnLHeader() {'''

if target3 in content:
    content = content.replace(target3, replacement3)
else:
    print("Target 3 not found.")


# Call updateStreakBadge in init and commitTrade and importCSV
target4 = '''                this.renderTimeOfDayChart();'''
replacement4 = '''                this.renderTimeOfDayChart();
                this.updateStreakBadge();'''

if target4 in content:
    content = content.replace(target4, replacement4)
else:
    print("Target 4 not found.")

target5 = '''                        UI.renderOpportunityCostChart();'''
replacement5 = '''                        UI.renderOpportunityCostChart();
                        UI.updateStreakBadge();'''

if target5 in content:
    content = content.replace(target5, replacement5)
else:
    print("Target 5 not found.")


with open('pro-journal.html', 'w') as f:
    f.write(content)
