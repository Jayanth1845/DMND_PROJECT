import React, { useState } from "react";
import axios from "axios";
import "./Predict.css";

function Predict(){

const [title, setTitle] = useState("");
const [result, setResult] = useState(null);
const [loading, setLoading] = useState(false);

const predictMovie = async () => {

if(title.trim() === ""){
alert("Please enter a movie title");
return;
}

setLoading(true);

try{

const response = await axios.post("http://127.0.0.1:5000/predict",{
title: title
});

setResult(response.data);

}catch(error){

alert("Movie not found in dataset");

}

setLoading(false);

};

return(

<div className="predict-page">

<div className="predict-header">

<h1>🎬 Movie Rating Prediction</h1>

<p>
Enter a movie title to predict its rating using our
Machine Learning model trained on the MovieLens dataset.
</p>

</div>

<div className="predict-container">

<input
placeholder="Enter movie title (example: Toy Story)"
value={title}
onChange={(e)=>setTitle(e.target.value)}
/>

<button onClick={predictMovie}>
Predict Rating
</button>

</div>

{loading && (

<div className="loading">
Predicting rating...
</div>

)}

{result && (

<div className="result-card">

<h2>{result.movie}</h2>

<p>Predicted Rating</p>

<h3>⭐ {result.predicted_rating}</h3>

</div>

)}

{/* INFO SECTION */}

<div className="predict-info">

<div className="info-card">

<h3>🤖 Machine Learning</h3>

<p>
Predictions are generated using a Random Forest model trained
on thousands of movie ratings.
</p>

</div>

<div className="info-card">

<h3>📊 Smart Analysis</h3>

<p>
The system analyzes rating patterns and sentiment trends
from movie datasets.
</p>

</div>

<div className="info-card">

<h3>⚡ Real-time Prediction</h3>

<p>
Results are generated instantly through a Flask API connected
to the machine learning model.
</p>

</div>

</div>

</div>

)

}

export default Predict;