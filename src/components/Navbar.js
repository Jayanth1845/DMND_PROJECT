import React from "react";
import { NavLink } from "react-router-dom";
import "./Navbar.css";

function Navbar() {

return(

<nav className="navbar">

<h2 className="logo">🎬 Movie AI</h2>

<div className="menu">

<NavLink to="/" end>
Home
</NavLink>

<NavLink to="/predict">
Predict
</NavLink>

<NavLink to="/movies">
Movies
</NavLink>

<NavLink to="/dashboard">
Analytics
</NavLink>

</div>

</nav>

)

}

export default Navbar;