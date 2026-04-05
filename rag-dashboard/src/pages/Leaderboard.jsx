import {useEffect,useState} from "react"
import axios from "axios"
import {
BarChart,
Bar,
XAxis,
YAxis,
Tooltip,
CartesianGrid,
ResponsiveContainer
} from "recharts"

function Leaderboard(){

const [data,setData]=useState([])

useEffect(()=>{

axios.get("http://localhost:8080/experiments/leaderboard")
.then(res=>{

const formatted=res.data.map(p=>({
pipeline:p[0],
avgScore:p[1],
avgLatency:p[2]
}))

setData(formatted)

})

},[])

return(

<div style={{padding:"40px"}}>

<h1>Pipeline Leaderboard</h1>

<h3>Average Score</h3>

<ResponsiveContainer width="100%" height={300}>
<BarChart data={data}>
<CartesianGrid strokeDasharray="3 3"/>
<XAxis dataKey="pipeline"/>
<YAxis/>
<Tooltip/>
<Bar dataKey="avgScore" fill="#10b981"/>
</BarChart>
</ResponsiveContainer>

<h3 style={{marginTop:"40px"}}>Average Latency</h3>

<ResponsiveContainer width="100%" height={300}>
<BarChart data={data}>
<CartesianGrid strokeDasharray="3 3"/>
<XAxis dataKey="pipeline"/>
<YAxis/>
<Tooltip/>
<Bar dataKey="avgLatency" fill="#6366f1"/>
</BarChart>
</ResponsiveContainer>

</div>

)

}

export default Leaderboard