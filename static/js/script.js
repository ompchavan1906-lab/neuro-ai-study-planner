
document.addEventListener("DOMContentLoaded", () => {
    // Planner loading indicator
    const form = document.querySelector("form");
    const loading = document.getElementById("loading");
    const button = form?.querySelector('button[type="submit"]')
        || form?.querySelector("button");

    if (form) {
        form.addEventListener("submit", () => {
            if (loading) {
                loading.style.display = "block";
            }

            if (button) {
                button.innerText = "Generating...";
                button.disabled = true;
            }
        });
    }
});

// Focus timer
let time = 1500;
let interval = null;

function startTimer() {
    const timer = document.getElementById("timer");

    if (!timer) return;

    clearInterval(interval);

    interval = setInterval(() => {
        if (time <= 0) {
            clearInterval(interval);
            timer.innerText = "25:00";
            return;
        }

        const min = Math.floor(time / 60);
        const sec = time % 60;

        timer.innerText =
            min + ":" + String(sec).padStart(2, "0");

        time--;
    }, 1000);
}

function stopTimer() {
    clearInterval(interval);
    interval = null;
}
