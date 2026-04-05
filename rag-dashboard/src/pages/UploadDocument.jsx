import axios from "axios"

function UploadDocument(){

const upload = async(e)=>{

const file = e.target.files[0]

const form = new FormData()

form.append("file",file)

await axios.post("http://localhost:8000/upload",form)

alert("Document indexed")

}

return(

<div style={{padding:"40px"}}>

<h1>Upload Knowledge Document</h1>

<input type="file" onChange={upload}/>

</div>

)

}

export default UploadDocument