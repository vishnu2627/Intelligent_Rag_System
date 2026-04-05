import { BrowserRouter, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";

import Dashboard from "./pages/Dashboard";
import Leaderboard from "./pages/Leaderboard";
import RunExperiment from "./pages/RunExperiment";
import UploadDocument from "./pages/UploadDocument";
import ExperimentComparison from "./pages/ExperimentComparison";

function App(){

return(

<BrowserRouter>

<Navbar/>

<Routes>

<Route path="/" element={<Dashboard/>}/>
<Route path="/leaderboard" element={<Leaderboard/>}/>
<Route path="/run" element={<RunExperiment/>}/>
<Route path="/upload" element={<UploadDocument/>}/>
<Route path="/compare" element={<ExperimentComparison/>}/>

</Routes>

</BrowserRouter>

)

}

export default App