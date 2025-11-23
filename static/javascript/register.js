function show_hide_degree(){
    let drop_down=document.getElementById("usertype")
    let degree_div=document.getElementById("deggre_div")
    let degree=document.getElementById("degree")
    if(drop_down.value=="admin"){
        degree_div.hidden=true
        degree.hidden=true
        degree.required=false
    }else{
        degree_div.hidden=false
        degree.hidden=false
        degree.required=true
    }
}