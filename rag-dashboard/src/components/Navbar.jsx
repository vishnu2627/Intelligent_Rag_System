import { Link } from "react-router-dom";

function Navbar(){

return(

<div style={{
width:"100%",
display:"flex",
justifyContent:"space-between",
alignItems:"center",
padding:"20px 40px",
background:"#1e293b",
color:"white"
}}>
<h2>RAG Optimizer</h2>

<Link to="/" style={{color:"white"}}>Dashboard</Link>
<Link to="/leaderboard" style={{color:"white"}}>Leaderboard</Link>
<Link to="/run" style={{color:"white"}}>Run Experiment</Link>
<Link to="/upload" style={{color:"white"}}>Upload Docs</Link>
<Link to="/compare" style={{color:"white"}}>Compare</Link>

</div>

)

}

export default Navbar