function checkWebsite(){

let url=document.getElementById("url").value;

let result=document.getElementById("result");

if(url==""){

result.innerHTML="❌ Please Enter Website URL";

result.style.color="yellow";

return;

}

if(url.startsWith("https://")){

result.innerHTML="✅ Website Looks Safe";

result.style.color="lightgreen";

}
else{

result.innerHTML="⚠️ Suspicious Website";

result.style.color="red";

}

}