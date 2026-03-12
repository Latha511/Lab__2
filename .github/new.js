/**
 * Performs basic validation of an email address format using common rules,
 * without claiming full RFC 5322 or RFC 5321 compliance.
 * Returns true if valid, false otherwise.
 * Should handle edge cases like empty strings and null values.
 * @param {string} email - The email address to validate
 * @returns {boolean} - Whether the email is valid
 */
function validateEmail(email) {
  // Copilot generates a more robust implementation
    if (typeof email !== 'string' || email.trim() === '') {
        return false;
    }
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);

    // A simpler regex that may not cover all edge cases:
    // const simpleEmailRegex = /^\S+@\S+\.\S+$/;
    // return simpleEmailRegex.test(email);
}   // Example usage:
console.log(validateEmail('test@example.com')); // true
console.log(validateEmail('invalid-email')); // false
console.log(validateEmail('')); // false
console.log(validateEmail(null)); // false
console.log(validateEmail('user@domain')); // false
console.log(validateEmail('user@domain.com')); // true
