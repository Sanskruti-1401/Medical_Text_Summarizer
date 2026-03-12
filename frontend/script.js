async function summarize(){

const text = document.getElementById("inputText").value;

if(text.trim()===""){
alert("Please enter text");
return;
}

document.getElementById("loader").style.display="block";

try{

const response = await fetch("http://127.0.0.1:8000/summarize",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({text:text})

});

const data = await response.json();

document.getElementById("extractive").innerText=data.extractive_summary;

document.getElementById("abstractive").innerText=data.abstractive_summary;

}

catch(error){

alert("Backend not running");

}

document.getElementById("loader").style.display="none";

}