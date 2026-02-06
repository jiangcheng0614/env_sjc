// Generated JS code for Apifox to request AgentQL API

var myHeaders = new Headers();
myHeaders.append("X-API-Key", "9be7wrQo1m8xFoKqqwRBBYFmM6AcC1bJKXIE43KTuvMW9QaT-MHGfw");
myHeaders.append("User-Agent", "Apifox/1.0.0 (https://apifox.com)");
myHeaders.append("Content-Type", "application/json");
myHeaders.append("Accept", "*/*");
myHeaders.append("Host", "api.agentql.com");
myHeaders.append("Connection", "keep-alive");
myHeaders.append("Cookie", "AWSALB=SHyIPgU1jGoyUdRT2iN8R3dtkAW439G4M54FBAJvCSWFObhNSLkt1RjIm2897AulQ10zQnPgr9MmiFHrAWui590UVOPJubDMojJJRV20vMjpkzf6h+YwKUMSFD0b; AWSALBCORS=SHyIPgU1jGoyUdRT2iN8R3dtkAW439G4M54FBAJvCSWFObhNSLkt1RjIm2897AulQ10zQnPgr9MmiFHrAWui590UVOPJubDMojJJRV20vMjpkzf6h+YwKUMSFD0b");

var raw = JSON.stringify({
  "query": "{ title }",
  "url": "https://www.yingdao.com/yddoc/rpa/zh-CN/785078944966234112",
  "params": {
    "wait_for": 0,
    "is_scroll_to_bottom_enabled": false,
    "mode": "fast",
    "is_screenshot_enabled": false,
    "browser_profile": "stealth"
  }
});

var requestOptions = {
  method: 'POST',
  headers: myHeaders,
  body: raw,
  redirect: 'follow'
};

fetch("https://api.agentql.com/v1/query-data", requestOptions)
  .then(response => response.text())
  .then(result => console.log(result))
  .catch(error => console.log('error', error));
