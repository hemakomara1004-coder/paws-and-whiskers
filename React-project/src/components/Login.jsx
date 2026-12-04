import { useState } from "react";
import axios from "axios";

function Login() {
    const [formData, setFormData] = useState({
        email: "",
        password: ""
    });

    const [profile, setProfile] = useState({
        username: "",
        email: "",
        phone: ""
    });

    const [userId, setUserId] = useState(null);
    const [message, setMessage] = useState("");

    const [resetEmail, setResetEmail] = useState("");
    const [otp, setOtp] = useState("");
    const [newPassword, setNewPassword] = useState("");

    // LOGIN FORM
    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    // PROFILE FORM
    const handleProfileChange = (e) => {
        setProfile({
            ...profile,
            [e.target.name]: e.target.value
        });
    };

    // LOGIN
    const handleSubmit = async (e) => {
        e.preventDefault();

        try {
            const response = await axios.post(
                "http://localhost:8000/login/",
                formData
            );

            const token = response.data.token;
            const id = response.data.user.id;

            localStorage.setItem("token", token);
            localStorage.setItem("userId", id);

            setUserId(id);

            const headers = {
                Authorization: `Token ${token}`
            };

            const dashboardResponse = await axios.get(
                `http://localhost:8000/dashboard/${id}/`,
                { headers }
            );

            const profileResponse = await axios.get(
                `http://localhost:8000/profile/${id}/`,
                { headers }
            );

            setProfile(profileResponse.data);

            setMessage(dashboardResponse.data.message);

        } catch (error) {
            setMessage(
                JSON.stringify(
                    error.response?.data || error.message,
                    null,
                    2
                )
            );
        }
    };

    // UPDATE PROFILE
    const updateProfile = async (e) => {
        e.preventDefault();

        try {
            const token = localStorage.getItem("token");

            const response = await axios.put(
                `http://localhost:8000/profile/${userId}/`,
                profile,
                {
                    headers: {
                        Authorization: `Token ${token}`
                    }
                }
            );

            setProfile(response.data.user);
            setMessage(response.data.message);

        } catch (error) {
            setMessage(
                JSON.stringify(
                    error.response?.data || error.message,
                    null,
                    2
                )
            );
        }
    };

    // LOGOUT
    const handleLogout = async () => {
        try {
            const token = localStorage.getItem("token");

            const response = await axios.post(
                "http://localhost:8000/logout/",
                {},
                {
                    headers: {
                        Authorization: `Token ${token}`
                    }
                }
            );

            localStorage.removeItem("token");
            localStorage.removeItem("userId");

            setUserId(null);

            setProfile({
                username: "",
                email: "",
                phone: ""
            });

            setMessage(response.data.message);

        } catch (error) {
            setMessage(
                JSON.stringify(
                    error.response?.data || error.message,
                    null,
                    2
                )
            );
        }
    };

    // FORGOT PASSWORD
    const handleForgotPassword = async () => {
        try {
            const response = await axios.post(
                "http://localhost:8000/forgot-password/",
                {
                    email: resetEmail
                }
            );

            setMessage(response.data.message);

        } catch (error) {
            setMessage(
                error.response?.data?.error || error.message
            );
        }
    };

    // RESET PASSWORD
    const handleResetPassword = async () => {
        try {
            const response = await axios.post(
                "http://localhost:8000/reset-password/",
                {
                    email: resetEmail,
                    otp: otp,
                    new_password: newPassword
                }
            );

            setMessage(response.data.message);

            setOtp("");
            setNewPassword("");

        } catch (error) {
            setMessage(
                error.response?.data?.error || error.message
            );
        }
    };

    return (
        <div>
            <h2>Login - Paws and Whiskers</h2>

            {!userId && (
                <>
                    <form onSubmit={handleSubmit}>
                        <input
                            type="email"
                            name="email"
                            placeholder="Email"
                            value={formData.email}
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

                        <button type="submit">
                            Login
                        </button>
                    </form>

                    <h3>Forgot Password?</h3>

                    <input
                        type="email"
                        placeholder="Enter your registered email"
                        value={resetEmail}
                        onChange={(e) =>
                            setResetEmail(e.target.value)
                        }
                    />

                    <button
                        type="button"
                        onClick={handleForgotPassword}
                    >
                        Send OTP
                    </button>

                    <h3>Reset Password</h3>

                    <input
                        type="text"
                        placeholder="Enter OTP"
                        value={otp}
                        onChange={(e) =>
                            setOtp(e.target.value)
                        }
                    />

                    <input
                        type="password"
                        placeholder="Enter new password"
                        value={newPassword}
                        onChange={(e) =>
                            setNewPassword(e.target.value)
                        }
                    />

                    <button
                        type="button"
                        onClick={handleResetPassword}
                    >
                        Reset Password
                    </button>
                </>
            )}

            {userId && (
                <div>
                    <h2>My Profile</h2>

                    <form onSubmit={updateProfile}>
                        <input
                            type="text"
                            name="username"
                            placeholder="Username"
                            value={profile.username}
                            onChange={handleProfileChange}
                            required
                        />

                        <input
                            type="email"
                            name="email"
                            placeholder="Email"
                            value={profile.email}
                            onChange={handleProfileChange}
                            required
                        />

                        <input
                            type="text"
                            name="phone"
                            placeholder="Phone"
                            value={profile.phone}
                            onChange={handleProfileChange}
                            required
                        />

                        <button type="submit">
                            Update Profile
                        </button>
                    </form>

                    <button
                        type="button"
                        onClick={handleLogout}
                    >
                        Logout
                    </button>
                </div>
            )}

            <p>{message}</p>
        </div>
    );
}

export default Login;
