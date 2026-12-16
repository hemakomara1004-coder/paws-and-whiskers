import { useState } from "react";
import axios from "axios";

function Register({ onLogin }) {
    const [formData, setFormData] = useState({
        username: "",
        email: "",
        phone: "",
        password: "",
        confirmPassword: ""
    });

    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(false);

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setMessage("");

        if (formData.password !== formData.confirmPassword) {
            setMessage("Passwords do not match.");
            return;
        }

        setLoading(true);

        try {
            const response = await axios.post(
                "http://127.0.0.1:8000/register/",
                {
                    username: formData.username,
                    email: formData.email,
                    phone: formData.phone,
                    password: formData.password
                }
            );

            setMessage(response.data.message || "Registration successful. Please login.");

            setFormData({
                username: "",
                email: "",
                phone: "",
                password: "",
                confirmPassword: ""
            });

        } catch (error) {
            setMessage(
                JSON.stringify(
                    error.response?.data || error.message || "Registration failed"
                )
            );
        } finally {
            setLoading(false);
        }
    };

    return (
        <div>
            <h2>Register - Paws and Whiskers</h2>

            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    name="username"
                    placeholder="Username"
                    value={formData.username}
                    onChange={handleChange}
                    required
                />

                <input
                    type="email"
                    name="email"
                    placeholder="Email"
                    value={formData.email}
                    onChange={handleChange}
                    required
                />

                <input
                    type="tel"
                    name="phone"
                    placeholder="Phone Number"
                    value={formData.phone}
                    onChange={handleChange}
                    required
                />

                <input
                    type="password"
                    name="password"
                    placeholder="Password"
                    value={formData.password}
                    onChange={handleChange}
                    required
                />

                <input
                    type="password"
                    name="confirmPassword"
                    placeholder="Confirm Password"
                    value={formData.confirmPassword}
                    onChange={handleChange}
                    required
                />

                <button type="submit" disabled={loading}>
                    {loading ? "Registering..." : "Register"}
                </button>
            </form>

            <p>{message}</p>

            <p>
                Already have an account?
                <button type="button" onClick={onLogin}>
                    Login Here
                </button>
            </p>
        </div>
    );
}

export default Register;