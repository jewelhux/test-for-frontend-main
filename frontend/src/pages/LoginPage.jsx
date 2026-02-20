import { useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { Navigate, useLocation, useNavigate } from "react-router-dom";

import { loginThunk } from "../features/auth/authThunks";

export const LoginPage = () => {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const location = useLocation();

  const [username, setUsername] = useState("root");
  const [password, setPassword] = useState("root");

  const { accessToken, status, error } = useSelector((state) => state.auth);

  if (accessToken) {
    const target = location.state?.from?.pathname || "/profile";
    return <Navigate to={target} replace />;
  }

  const handleSubmit = async (event) => {
    event.preventDefault();
    const result = await dispatch(loginThunk({ username, password }));
    if (result.ok) {
      navigate("/profile", { replace: true });
    }
  };

  return (
    <section className="login-page">
      <form className="card" onSubmit={handleSubmit}>
        <h2>Авторизация</h2>
        <label>
          Username
          <input value={username} onChange={(e) => setUsername(e.target.value)} required />
        </label>
        <label>
          Password
          <input
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            type="password"
            required
          />
        </label>
        <button type="submit" disabled={status === "loading"}>
          {status === "loading" ? "Вход..." : "Войти"}
        </button>
        {error ? <p className="error-text">{error}</p> : null}
      </form>
    </section>
  );
};
