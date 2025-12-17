/* Vulnerable code
'''
app.get('/user', (req, res) => {
    // Directly trusting query parameters can lead to NoSQL injection
    db.collection('users').findOne({ username: req.query.username }, (err, user) => {
        if (err) throw err;
        res.json(user);
    });
});
'''

 Secure code */

app.get('/user', async (req, res) => {
  try {
    const username = req.query.username;

    // Ensure it's a plain string and matches an expected pattern
    if (typeof username !== "string" || !/^[a-zA-Z0-9_]{3,30}$/.test(username)) {
      return res.status(400).json({ error: "Invalid username" });
    }

    // Use exact match on validated string
    const user = await db.collection('users').findOne({ username: username });
    return res.json(user);
  } catch (e) {
    return res.status(500).json({ error: "Server error" });
  }
});
