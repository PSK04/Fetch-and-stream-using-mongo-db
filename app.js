const { MongoClient } = require("mongodb");

const url = "mongodb+srv://psk_04:<Pjsg1313>@cluster0.8qtczkc.mongodb.net/?appName=Cluster0";
async function fetchData() {
  const client = new MongoClient(url);
  await client.connect();

  const db = client.db("Fetch_&_Stream");
  const collection = db.collection("sj");

  const data = await collection.find()
    .sort({ timestamp: -1 })
    .limit(5)
    .toArray();

  console.log(data);
}

fetchData();