import { NavLink, useNavigate } from "react-router-dom";
import { useDispatch, useSelector } from "react-redux";

import { logoutThunk } from "../features/auth/authThunks";

export const Layout = ({ children }) => {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const { username } = useSelector((state) => state.auth);

  const handleLogout = async () => {
    await dispatch(logoutThunk());
    navigate("/login", { replace: true });
  };

  return (
    <div className="app-shell">
      <header className="app-shell__header">
        <h1>Frontend Test Task</h1>
        <div className="app-shell__controls">
          <span>{username || "anonymous"}</span>
          <button type="button" onClick={handleLogout}>
            Выйти
          </button>
        </div>
      </header>
      <nav className="app-shell__nav">
        <NavLink to="/profile">Профиль</NavLink>
        <NavLink to="/chat">Чат</NavLink>
      </nav>
      <main className="app-shell__content">{children}</main>
    </div>
  );
};
