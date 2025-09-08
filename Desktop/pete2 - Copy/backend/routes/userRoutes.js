import express from "express";
import multer from "multer";
import {
  registerUser,
  getUsers,
  updateUser,
  deleteUser
} from "../controllers/userController.js";

const router = express.Router();

// Multer setup
const storage = multer.diskStorage({
  destination: (req, file, cb) => cb(null, "uploads/"),
  filename: (req, file, cb) => cb(null, Date.now() + "-" + file.originalname)
});
const upload = multer({ storage });

// Routes
router.post("/register", upload.single("profilePic"), registerUser);
router.get("/", getUsers);
router.put("/:id", upload.single("profilePic"), updateUser);
router.delete("/:id", deleteUser);

export default router;
