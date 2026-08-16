// Grab DOM elements
const roomTempEl = document.getElementById('roomTemp');
const studentCountEl = document.getElementById('studentCount');
const acStatusEl = document.getElementById('acStatus');
const savingsPctEl = document.getElementById('savingsPct');
const moneySavedEl = document.getElementById('moneySaved');
const pointsEarnedEl = document.getElementById('pointsEarned');
const rewardTierEl = document.getElementById('rewardTier');
const actionListEl = document.getElementById('actionList');
const simulateBtn = document.getElementById('simulateBtn');

// State tracker to toggle simulation
let isSimulatedEmpty = false;

// Function to update the UI based on state
function updateDashboard() {
    if (isSimulatedEmpty) {
        // State when classroom is empty (Triggers optimization rules)
        studentCountEl.textContent = "0";
        roomTempEl.textContent = "26.5";
        acStatusEl.textContent = "OFF (Optimized)";
        savingsPctEl.textContent = "30.4%";
        moneySavedEl.textContent = "1,850";
        pointsEarnedEl.textContent = "20";
        rewardTierEl.textContent = "Priority & Certificate Unlocked 🌟";
        
        // Update actions list
        actionListEl.innerHTML = `
            <li>✅ Detected 0 students in section: Turned off zone fans automatically.</li>
            <li>✅ Cycled AC compressor off to maintain baseline comfort without waste.</li>
            <li>✨ Target efficiency threshold (~30.4%) successfully achieved!</li>
        `;
        
        simulateBtn.textContent = "Reset Classroom State";
        simulateBtn.style.backgroundColor = "#dc2626"; // Red color for reset
    } else {
        // Normal populated classroom state
        studentCountEl.textContent = "35";
        roomTempEl.textContent = "25.0";
        acStatusEl.textContent = "ON";
        savingsPctEl.textContent = "3.2%";
        moneySavedEl.textContent = "150";
        pointsEarnedEl.textContent = "3";
        rewardTierEl.textContent = "Break-Even Point (Normal)";
        
        // Update actions list
        actionListEl.innerHTML = `
            <li>ℹ️ Normal classroom operation. Monitoring thermal load and active occupancy.</li>
        `;
        
        simulateBtn.textContent = "Simulate Empty Room";
        simulateBtn.style.backgroundColor = "#2563eb"; // Blue color
    }
}

// Event listener for the simulation button
simulateBtn.addEventListener('click', () => {
    isSimulatedEmpty = !isSimulatedEmpty;
    updateDashboard();
});