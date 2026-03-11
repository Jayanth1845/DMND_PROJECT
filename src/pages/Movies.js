import React,{useEffect,useState} from "react";
import axios from "axios";

function Movies(){

const [movies,setMovies] = useState([]);

useEffect(()=>{

axios.get("http://127.0.0.1:5000/movies")
.then(res=>{
setMovies(res.data);
})

},[])

return(

<div>

<h2 style={{textAlign:"center",marginTop:"40px"}}>Movie Dataset</h2>

<div className="movie-grid">

{movies.map((movie,index)=>(
<div key={index} className="movie-card">
{movie}
</div>
))}

</div>

</div>

)

}

export default Movies;