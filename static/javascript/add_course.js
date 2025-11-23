function addDropdown(unique_courses) {
  let old_btn=document.getElementById("add_pre")
  old_btn.remove()
//     //console.log(unique_courses_list)
if (typeof unique_courses === "string") {
    //it is text the first time that it comes from python BUT the next times it is a list
  let fixed = unique_courses.replace(/'/g, '"');  // replace ' with " 
  //so i have ti convert the string to list
   unique_courses=JSON.parse(fixed)
}


  const container = document.getElementById('dropdown-container');
  const select = document.createElement('select');
  select.name = 'prerequisites';
  const op1 = new Option("Please Select", "");
  select.add(op1);
  const op2 = new Option("None", "None");
  select.add(op2);
  for(unique_course of unique_courses){
    const op = new Option(unique_course, unique_course);
  

    select.add(op);
  }
  
 

  container.appendChild(document.createElement('br'));//br changes the line
  container.appendChild(select);
  const but=document.createElement("button")
  but.innerText="Add Prerequisite"
  but.type="button"
  but.id="add_pre"
  but.onclick=function(){
    addDropdown(unique_courses)
  }
  container.appendChild(but)
}

function create_select_emphasis(emphasis_list,course_emphasis_list){
 
  console.log("emphasis_list",emphasis_list)
  let drop_down_div = document.getElementById('dropdown-container-emphasis');
  if(!drop_down_div){
    drop_down_div=document.createElement("div")
    drop_down_div.id='dropdown-container-emphasis'
    let emphasis_div=document.getElementById("emphasis_div")
    emphasis_div.appendChild(drop_down_div)
  }
  
  if(course_emphasis_list && course_emphasis_list.length>0){//if the specific course i want to update has emphasis 
    for(let cou_emp of course_emphasis_list){
      
      let select=document.createElement("select")
      // from course database i have named it coure_path and there is the number of the path 
      select.id="courseemphasis"
      select.name="courseemphasis"
      let opt1=document.createElement("option")
      opt1.value=""
      opt1.innerText="Please Select"
      select.appendChild(opt1)
      //add course
    
      for(let emp of emphasis_list){
        let opt=document.createElement("option")
        opt.value=emp.id
        // emphasis_name from emphasis databae 
        opt.innerText=emp.emphasis_name
        //in each select i want to out the pre selected emphasis for example Games, Software Development
        if(cou_emp.emphasis_id===emp.id){
          opt.selected=true
        }
        select.appendChild(opt)
      }
      drop_down_div.appendChild(select)
    }
  }
  else{//when the specific course i want to update has not emphasis
    let select=document.createElement("select")
  // from course database i have named it coure_path and there is the number of the path 
    select.id="courseemphasis"
    select.name="courseemphasis"
    let opt1=document.createElement("option")
    opt1.value=""
    opt1.innerText="Please Select"
    select.appendChild(opt1)
    //add course
  
    for(let emp of emphasis_list){
      let opt=document.createElement("option")
      opt.value=emp.id
      // emphasis_name from emphasis databae 
      opt.innerText=emp.emphasis_name
      select.appendChild(opt)
    }
    drop_down_div.appendChild(select)
  }
  
  

  let button =document.createElement("button")
  button.type="button"
  button.innerText="Add Emphasis"
  button.onclick=function(){
    create_select_emphasis(emphasis_list)
  }
  
  drop_down_div.appendChild(button)
}


// when it goes to emphasis and choose empasis, show a drop down with emphasis for the specific degree
function emphasisOfDegree(emphasis,unique_degrees,course_emphasis_list){
  // console.log(course_emphasis_list)
  // console.log("emp",emphasis)
  // console.log("deg",unique_degrees)
  
  
   if (typeof emphasis === "string") {
    //it is text the first time that it comes from python BUT the next times it is a list
    let fixed = emphasis.replace(/'/g, '"');  // replace ' with " 
    //so i have ti convert the string to list
    emphasis=JSON.parse(fixed)
  }
  if (typeof unique_degrees === "string") {
    //it is text the first time that it comes from python BUT the next times it is a list
    let fixed = unique_degrees.replace(/'/g, '"');  // replace ' with " 
    //so i have ti convert the string to list
    unique_degrees=JSON.parse(fixed)
  }
  if (typeof course_emphasis_list === "string") {
    //it is text the first time that it comes from python BUT the next times it is a list
    let fixed = course_emphasis_list.replace(/'/g, '"');  // replace ' with " 
    //so i have ti convert the string to list
    try{
      course_emphasis_list=JSON.parse(fixed)
    }catch{
      course_emphasis_list=[]
    }
    
  }
  let course_path_div=document.getElementById("course_path")
  let course_path=course_path_div.value
  let emphasis_div=document.getElementById("emphasis_div")
  // Emphasis from views 
  if(course_path==="Emphasis"){

    // first we take the degree when we choose the empasis 
    // i take the id from html which is degree
    let degree_div=document.getElementById("degree")
    let degree=degree_div.value 
    console.log("degree geted",degree)
    // take all the emphasis from javascript
    let degree_id
    // i found the id 
    // console.log("unique_degrees",unique_degrees)
    for(let deg of unique_degrees){
      // console.log("d",deg)
      if(deg.degree===degree || deg.id===parseInt(degree,10)){
        degree_id=deg.id
        //console.log(deg.id,degree_id)
        
        break
      }
    }
    // console.log("degree_id",degree_id)
    // the list i put inside the emphasis for the specific degree 
    let emphasis_list=[]
    // i go one by one inside 
    for(let emp of emphasis){
      if(emp.degree===degree_id){
        emphasis_list.push(emp)
      }
    }
    // console.log("emphasis_list2",emphasis_list)
    // i take the id from html which is emphasis_div
    
    // adiazw whatever has inside in html
    // to metatrepei se adio keimeno 
    emphasis_div.innerHTML=""

  // twra afoy ta exafanisa prepei na ta emfanisw 
    let label_div=document.createElement("div")
    let label=document.createElement("label")
    // pairnv opws ta exw sto html gia na emfanistoun 
    label.for="courseemphasis"
    label.className="form-label"
    label.innerText="Course Emphasis"
    // bazw san paidi tou mesa to label giati sto hmtl einai etsi 
    label_div.appendChild(label)

    emphasis_div.appendChild(label_div)
    // i create the drop down 
    let drop_down_div=document.createElement("div")
    drop_down_div.id="dropdown-container-emphasis"
    create_select_emphasis(emphasis_list,course_emphasis_list)

    emphasis_div.appendChild(drop_down_div)
  }else{
    emphasis_div.innerHTML=""
  }

}