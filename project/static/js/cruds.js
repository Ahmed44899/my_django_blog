let title = document.getElementById('title');
let price = document.getElementById('price');
let taxes = document.getElementById('taxes');
let ads = document.getElementById('ads');
let discount = document.getElementById('discount');
let total = document.getElementById('total');
let count = document.getElementById('count');
let category = document.getElementById('category');
let search = document.getElementById('search');
let create = document.getElementById('create');
let search_title = document.getElementById('search_title');
let search_category = document.getElementById('search_category');
let tbody = document.getElementById('table');
let mode = 'create';
let temp;

console.log(title,price,taxes,ads,discount,total,count,category,search);
function get_total(){
    if (price.value != ''){
        let result = +price.value + +taxes.value + +ads.value - +discount.value;
        total.innerHTML = result;
        total.style.backgroundColor = "green";
    } else {
         total.style.backgroundColor = "red";
         total.innerHTML = 0;
    }
}

let products_data;
if (localStorage.products != null){
    products_data = JSON.parse(localStorage.products);
}else {
    products_data = [];
}

let new_product = {
        title: title.value,
        price: price.value,
        taxes: taxes.value,
        ads: ads.value,
        discount: discount.value,
        total: total.innerHTML,
        count: count.value,
        category: category.value
    } 


    create.addEventListener('click',() => {
        if(price.value !== '' && taxes.value !== '' && title.value !== ''){
        new_product = {
        title: title.value,
        price: price.value,
        taxes: taxes.value,
        ads: ads.value,
        discount: discount.value,
        total: total.innerHTML,
        count: count.value,
        category: category.value
    }
     if (mode === 'create'){
    if (new_product.count>1){
        for(let i = 0; i < new_product.count; i++){
            products_data.push(new_product);
        } 
        } else {
         products_data.push(new_product);
        }         
        } else { //mode = update
        products_data[temp] = new_product; // temp is the index of updated row to be updated in array
        create.innerHTML = 'Create';
        mode = 'create';
        count.style.display = 'inline'
    }
}
    
    localStorage.setItem('products', JSON.stringify(products_data));
    console.log(products_data);
    clear_data();
    show_data();
}) 


function clear_data(){
    let data = [title,price,taxes,ads,discount,count,category];
    for (let i = 0; i < data.length; i++){
        data[i].value = '';
    }
    total.innerHTML = '';
}
   
function show_data(){
    let table = '';
    tbody = document.getElementById('table');
    for (let i = 0; i < products_data.length; i++){
        table += `
        <tr>
                    <td>${i+1}</td>
                    <td>${products_data[i].title}</td>
                    <td>${products_data[i].price}</td>
                    <td>${products_data[i].taxes}</td>
                    <td>${products_data[i].ads}</td>
                    <td>${products_data[i].discount}</td>
                    <td>${products_data[i].total}</td>
                    <td>${products_data[i].category}</td>
                    <td><button onclick = "update_row(${i})" class="update_btn">Update</button></td>
                    <td><button onclick = "delete_row(${i})" class="delete_btn">Delete</button></td>
                </tr>
        `
}
   tbody.innerHTML = table;
   DeleteAll();
   get_total();
}

let delete_all_div = document.getElementById('delete_all');
let delete_all_btn = document.createElement('button');


function DeleteAll (){
    if (products_data.length != 0 ){
    delete_all_btn.innerHTML= `Delete All (${products_data.length})`
    delete_all_btn.id = "delete_all_btn";
    delete_all_div.appendChild(delete_all_btn);
    delete_all_btn.onclick = () => {
        products_data = [];
        localStorage.removeItem('products');
        show_data();
        delete_all_btn.remove();
    }
}
}

function delete_row(i){
    if (products_data.length>1){
        products_data.splice(i,1);
        localStorage.products = JSON.stringify(products_data);
    } else if (products_data.length == 1)  {
        let delete_all_btn = document.getElementById("delete_all_btn");
        products_data = [];
        localStorage.removeItem('products');
        show_data();
        delete_all_btn.remove();
    }
    show_data();
}


function update_row(i){
    //lma ados update y5leni a3ml create
    //y5li l zorar esmo update (inner html)
    //ytl3 l byanat bt3t l object fo2 fl inputs
    //lma ados update yrg3 l byanat f nfs l mkan (re-assignment)
    //yrg3 esm l zorar l create tany
    title.value = products_data[i].title;
    price.value = products_data[i].price;
    taxes.value = products_data[i].taxes;
    ads.value = products_data[i].ads;
    discount.value = products_data[i].discount;
    category.value = products_data[i].category;
    get_total();
    create.innerHTML = 'Update';
    count.style.display = 'none';
    mode = 'update';
    temp = i;
    scroll({
        top: 0,
        behavior: "smooth",
    })
    }
    
    show_data();
    
    function search_btn (){

        function run_search(field){
        search.focus();
        search.placeholder = (`Search by ${field}`);
        //if search by category button pressed > look for input search in products_data[i].category> show only needed data
        //if search by title pressed > look for input search in products_data[i].title > show only needed data
        //if input not in both > return not found
        let mode;
        let table = '';
        tbody.innerHTML = table;
        for (let i = 0; i < products_data.length; i++){
            mode = products_data[i][field];
                if(mode.toLowerCase().includes(search.value.toLowerCase())&& search.value!= ''){
                    table += `
                    <tr>
                                <td>${i+1}</td>
                                <td>${products_data[i].title}</td>
                                <td>${products_data[i].price}</td>
                                <td>${products_data[i].taxes}</td>
                                <td>${products_data[i].ads}</td>
                                <td>${products_data[i].discount}</td>
                                <td>${products_data[i].total}</td>
                                <td>${products_data[i].category}</td>
                                <td><button onclick = "update_row(${i})" class="update_btn">Update</button></td>
                                <td><button onclick = "delete_row(${i})" class="delete_btn">Delete</button></td>
                            </tr>
                    `
}
}
 if (table == ''){
        tbody.innerHTML = '<tr><td colspan="10">Not Found</td></tr>'
    } else {
        tbody.innerHTML = table;
    }
DeleteAll();
get_total();
}
search.onkeyup = () => {
    if (search.placeholder == `Search by title`){
        run_search('title');
    }
    else if (search.placeholder == `Search by category`){
        run_search('category');
    }
};
search_title.onclick = () => {run_search('title')};
search_category.onclick = () => {run_search('category')};          
}
        //if search by category button pressed > look for input search in products_data[i].category> show only needed data
        //if search by title pressed > look for input search in products_data[i].title > show only needed data
        //if input not in both > return not found
        
search_btn();
