document.getElementById("send-btn").addEventListener("click", sendMessage);

document.getElementById("user-input").addEventListener("keypress", function(e){
if(e.key === "Enter"){
sendMessage();
}
});

function sendMessage(){

let input = document.getElementById("user-input");
let message = input.value.trim();

if(message === "") return;

addMessage(message,"user");

input.value="";

fetch("/chat",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
message:message
})
})
.then(response=>response.json())
.then(data=>{
console.log("Response from server:", data);
if(data.reply){
addMessage(data.reply,"bot");
}else{
console.error("No reply in response:", data);
}
})
.catch(error=>{
console.error("Fetch error:", error);
addMessage("Error connecting to server. Check console for details.","bot");
});

}

function addMessage(text,type){

let chatBox = document.getElementById("chat-box");

let div = document.createElement("div");

if(type === "user"){
div.className = "user";
}else{
div.className = "bot";
}

div.innerText = text;

chatBox.appendChild(div);

chatBox.scrollTop = chatBox.scrollHeight;

}