import db from "../db.js";
import sendMail from "../mailer.js";

export const registerUser = (req, res) => {
  const { name, email, password } = req.body;
  const profilePic = req.file ? req.file.filename : null;

  const sql =
    "INSERT INTO users (name, email, password, profilePic) VALUES (?, ?, ?, ?)";
  db.query(sql, [name, email, password, profilePic], async (err, result) => {
    if (err) {
      console.error("DB Error:", err);
      return res.status(500).json({ error: "Database error" });
    }

    try {
      await sendMail(
        email,
        "🎉 Welcome to Our App!",
        `Hello ${name},\n\nYour registration was successful!\n\nRegards,\nTeam`
      );
      res.json({ message: "User registered and email sent ✅" });
    } catch (mailErr) {
      console.error("Email error:", mailErr);
      res.json({ message: "User registered, but email not sent ❌" });
    }
  });
};

export const getUsers = (req, res) => {
  db.query("SELECT * FROM users", (err, results) => {
    if (err) {
      console.error("DB Error:", err);
      return res.status(500).json({ error: "Database error" });
    }
    res.json(results);
  });
};

export const updateUser = (req, res) => {
  const { id } = req.params;
  const { name, email, password } = req.body;
  const profilePic = req.file ? req.file.filename : null;

  const sql =
    "UPDATE users SET name=?, email=?, password=?, profilePic=? WHERE id=?";
  db.query(sql, [name, email, password, profilePic, id], (err) => {
    if (err) {
      console.error("DB Error:", err);
      return res.status(500).json({ error: "Database error" });
    }
    res.json({ message: "User updated successfully ✅" });
  });
};

export const deleteUser = (req, res) => {
  const { id } = req.params;

  const sql = "DELETE FROM users WHERE id=?";
  db.query(sql, [id], (err) => {
    if (err) {
      console.error("DB Error:", err);
      return res.status(500).json({ error: "Database error" });
    }
    res.json({ message: "User deleted successfully ❌" });
  });
};
