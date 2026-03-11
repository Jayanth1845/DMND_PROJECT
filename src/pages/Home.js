import React from "react";
import { useNavigate } from "react-router-dom";
import "./Home.css";

function Home(){

const navigate = useNavigate();

return(

<div className="home-container">

{/* HERO SECTION */}

<div className="hero">

<div className="hero-text">

<h1>🎬 Movie AI Platform</h1>

<p>
Predict movie ratings using Machine Learning and analyze
movie sentiments with an intelligent analytics platform.
</p>

<button 
className="explore-btn"
onClick={() => navigate("/movies")}
>
Explore Movies
</button>

</div>


<div className="hero-image">

<img
src="https://images.unsplash.com/photo-1489599849927-2ee91cede3ba"
alt="movie"
/>

</div>

</div>


{/* FEATURES SECTION */}

<div className="features">

<h2>Platform Features</h2>

<div className="feature-grid">

<div className="feature-card">
<h3>⭐ Rating Prediction</h3>
<p>
Predict movie ratings using a trained Random Forest Machine Learning model.
</p>
</div>

<div className="feature-card">
<h3>💬 Sentiment Analysis</h3>
<p>
Analyze audience opinions using Natural Language Processing techniques.
</p>
</div>

<div className="feature-card">
<h3>📊 Data Analytics</h3>
<p>
Visualize movie trends, ratings, and search behavior using analytics dashboards.
</p>
</div>

<div className="feature-card">
<h3>🗄 MongoDB Storage</h3>
<p>
Store user searches and movie data using MongoDB for scalable data analysis.
</p>
</div>

</div>

</div>

</div>

)

}

export default Home;