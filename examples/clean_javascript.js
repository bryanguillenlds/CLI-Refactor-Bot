/**
 * User processing module.
 *
 * Fetches user data from an API, filters active adults,
 * categorizes them by age group, and returns sorted results.
 */

const MINIMUM_ADULT_AGE = 18;
const YOUNG_AGE_THRESHOLD = 30;
const MIDDLE_AGE_THRESHOLD = 50;

/**
 * Fetch JSON data from a given URL.
 *
 * @param {string} url - The API endpoint to fetch from.
 * @returns {Promise<Object>} The parsed JSON response.
 * @throws {Error} If the request fails or returns a non-OK status.
 */
async function fetchData(url) {
  const response = await fetch(url);

  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }

  return response.json();
}

/**
 * Determine the age category for a given age.
 *
 * @param {number} age - The person's age.
 * @returns {string} One of "young", "middle", or "senior".
 */
function getAgeCategory(age) {
  if (age < YOUNG_AGE_THRESHOLD) return "young";
  if (age < MIDDLE_AGE_THRESHOLD) return "middle";
  return "senior";
}

/**
 * Build a user summary object from a raw user record.
 *
 * @param {Object} user - Raw user object with first, last, email, age.
 * @returns {Object} Summary with name, email, age, and category.
 */
function buildUserSummary(user) {
  return {
    name: `${user.first} ${user.last}`,
    email: user.email,
    age: user.age,
    category: getAgeCategory(user.age),
  };
}

/**
 * Process raw user data: filter active adults, categorize, and sort by name.
 *
 * @param {Array<Object>} users - Array of raw user records.
 * @returns {Array<Object>} Filtered, categorized, and sorted user summaries.
 */
function processUsers(users) {
  return users
    .filter((user) => user.age >= MINIMUM_ADULT_AGE && user.active === true)
    .map(buildUserSummary)
    .sort((a, b) => a.name.localeCompare(b.name));
}

async function main() {
  try {
    const data = await fetchData("https://api.example.com/users");
    const results = processUsers(data);
    console.log(results);
  } catch (error) {
    console.error(`Error: ${error.message}`);
  }
}

main();
