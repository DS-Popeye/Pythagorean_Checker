function run1(){
    var usr = document.getElementById("username");
    var psd = document.getElementById("password");
    usr = usr.value;
    psd = psd.value;

    var arr = Array.from(psd);
    var arr1 =[];
    console.log(arr);
    for(let i=0; i < 8; i++){
        console.log(arr[i]);
        arr1.push(arr[i]);
    }
    var arr2 = arr1.join("");
    console.log("New Array: ",arr1);
    console.log("New Array: ",arr2);
    
    console.log(usr.length);
    console.log(psd == "SWUSTCST");
    
    if(usr.length == "6"){
        if(arr2 == "SWUSTCST"){
            document.getElementById("body1").innerHTML = `
            <a href="./index.html" class="border-1  cursor-pointer hover:bg-slate-300 self-end w-auto p-3 rounded-xl bg-green-600d mb-10">Logout</a>
            <h1 class="self-center text-3xl">login Successfully</h1>
            <h1 class="self-center text-3xl">username: <span class="text-red-400">${usr}</span></h1>
            <h1 class="self-center text-3xl">username: <span class="text-red-400">${psd}</span></h1>
            `;
        }
        else{
            window.alert("Add SWUSTCST in first at the password")
        }
    } else(
        window.alert("Put 6 number only in username")
    )

    // document.getElementById("output").innerHTML = `<h1>Hello</h1>`;    
}