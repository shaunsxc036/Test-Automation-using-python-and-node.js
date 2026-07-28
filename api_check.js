
async function checkApiHealth() {
  const targetUrl = "https://jsonplaceholder.typicode.com/posts/1";
  console.log(`[BACKEND TEST] Pinging API Endpoint: ${targetUrl}...`);

  const startTime = Date.now();

  try {
    const response = await fetch(targetUrl);
    const responseTime = Date.now() - startTime;

    if (response.status === 200) {
      const data = await response.json();
      console.log("-----------------------------------------");
      console.log("STATUS: API IS UP AND RUNNING (200 OK)");
      console.log(`RESPONSE TIME: ${responseTime} ms`);
      console.log(`RETRIEVED DATA ID: ${data.id}`);
      console.log("-----------------------------------------");
    } else {
      console.log(`STATUS FAIL: Server returned code ${response.status}`);
    }
  } catch (error) {
    console.error(`ERROR: Could not connect to API -> ${error.message}`);
  }
}

checkApiHealth();