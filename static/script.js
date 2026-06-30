// ================================
// Password Strength Meter
// ================================

const password = document.getElementById("password");
const confirmPassword = document.getElementById("confirm_password");

const strength = document.getElementById("strength");
const strengthBar = document.getElementById("strengthBar");
const message = document.getElementById("message");

if (password && strength && strengthBar && message) {
    password.addEventListener("input", checkPasswordStrength);
}

function checkPasswordStrength() {

    let pass = password.value;

    let score = 0;

    let suggestions = [];

    // Length
    if (pass.length >= 8)
        score++;
    else
        suggestions.push("Use at least 8 characters");

    if (pass.length >= 12)
        score++;

    // Uppercase
    if (/[A-Z]/.test(pass))
        score++;
    else
        suggestions.push("Add an uppercase letter");

    // Lowercase
    if (/[a-z]/.test(pass))
        score++;
    else
        suggestions.push("Add a lowercase letter");

    // Number
    if (/[0-9]/.test(pass))
        score++;
    else
        suggestions.push("Add a number");

    // Special Character
    if (/[!@#$%^&*(),.?":{}|<>]/.test(pass))
        score++;
    else
        suggestions.push("Add a special character");

    // Determine Strength

    let text = "";
    let color = "";
    let width = "";

    if (score <= 2) {

        text = "Weak";
        color = "red";
        width = "25%";

    }

    else if (score <= 4) {

        text = "Medium";
        color = "orange";
        width = "60%";

    }

    else if (score == 5) {

        text = "Strong";
        color = "blue";
        width = "80%";

    }

    else {

        text = "Very Strong";
        color = "green";
        width = "100%";

    }

    strength.innerHTML = text;
    strength.style.color = color;

    strengthBar.style.width = width;
    strengthBar.style.backgroundColor = color;

    if (suggestions.length > 0) {

        message.innerHTML =
            "<b>Suggestions:</b><br>" +
            suggestions.join("<br>");

    }

    else {

        message.innerHTML =
            "<span style='color:green;'>Excellent Password!</span>";

    }

}

// ================================
// Confirm Password Validation
// ================================

if (confirmPassword && password) {

    confirmPassword.addEventListener("keyup", function () {

        const match = document.getElementById("match");

        if (!match) {
            return;
        }

        if (password.value === confirmPassword.value) {

            match.innerHTML = "Passwords Match";
            match.style.color = "green";

        }

        else {

            match.innerHTML = "Passwords Do Not Match";
            match.style.color = "red";

        }

    });

}

// ================================
// Show/Hide Password
// ================================

const togglePassword =
    document.getElementById("togglePassword");

if (togglePassword && password) {

    togglePassword.addEventListener("click", function () {

        if (password.type === "password") {

            password.type = "text";
            this.innerHTML = "Hide";

        }

        else {

            password.type = "password";
            this.innerHTML = "Show";

        }

    });

}

// ================================
// Show/Hide Confirm Password
// ================================

const toggleConfirm =
    document.getElementById("toggleConfirmPassword");

if (toggleConfirm && confirmPassword) {

    toggleConfirm.addEventListener("click", function () {

        if (confirmPassword.type === "password") {

            confirmPassword.type = "text";
            this.innerHTML = "Hide";

        }

        else {

            confirmPassword.type = "password";
            this.innerHTML = "Show";

        }

    });

}