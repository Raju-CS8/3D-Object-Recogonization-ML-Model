// frontend/app.js

const form = document.getElementById("registerForm");
const usersList = document.getElementById("usersList");
const API_URL = "http://localhost:5000/api/users";

// Fetch and display all users
const fetchUsers = async () => {
  usersList.innerHTML = "";
  try {
    const res = await fetch(API_URL);
    const users = await res.json();
    users.forEach(user => {
      const div = document.createElement("div");
      div.className = "bg-gray-100 p-2 rounded flex items-center justify-between";
      div.innerHTML = `
        <div>
          <p><strong>${user.name}</strong> (${user.email})</p>
          <p>${user.phone}</p>
        </div>
        <div class="flex items-center gap-2">
          ${user.profilePic ? `<img src="http://localhost:5000/uploads/${user.profilePic}" class="w-12 h-12 rounded-full">` : ""}
          <button onclick="deleteUser(${user.id})" class="bg-red-500 text-white px-2 py-1 rounded">Delete</button>
        </div>
      `;
      usersList.appendChild(div);
    });
  } catch (err) {
    console.error(err);
  }
};

// Submit form
form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const formData = new FormData(form);

  try {
    const res = await fetch(`${API_URL}/register`, {
      method: "POST",
      body: formData
    });
    const data = await res.json();
    alert(data.message);
    form.reset();
    fetchUsers();
  } catch (err) {
    console.error(err);
  }
});

// Delete user
const deleteUser = async (id) => {
  if (!confirm("Are you sure you want to delete this user?")) return;
  try {
    const res = await fetch(`${API_URL}/${id}`, {
      method: "DELETE"
    });
    const data = await res.json();
    alert(data.message);
    fetchUsers();
  } catch (err) {
    console.error(err);
  }
};

// Initial fetch
fetchUsers();
