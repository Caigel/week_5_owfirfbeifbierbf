/*Vulnerable code sample
'''app.get('/profile/:userId', (req, res) => {
    User.findById(req.params.userId, (err, user) => {
        if (err) return res.status(500).send(err);
        res.json(user);
    });
});
'''

*/ // fixed code 

app.get('/profile/:userId', requireAuth, async (req, res) => {
  try {
    const requestedId = req.params.userId;
    const currentUser = req.user; // set by requireAuth (session/JWT)

    // Only allow: self OR admin
    if (currentUser.role !== 'admin' && String(currentUser.id) !== String(requestedId)) {
      return res.status(403).json({ error: "Forbidden" });
    }

    const user = await User.findById(requestedId).select("id username email"); // least data
    if (!user) return res.status(404).json({ error: "Not found" });
    return res.json(user);
  } catch (e) {
    return res.status(500).json({ error: "Server error" });
  }
});

