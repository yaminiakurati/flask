use ("ecommerce");
//db.products.find().pretty()
// db.products.find({
//     category:"electronics"
// })
// db.products.find({
//     price:{$gt:800}
// })

// db.products.find({
//     price:{$gt:1000,$lte:5000}
// }) // condition based and(,) greater than 1000 ,less than 5000

db.products.find({
        $or:[{category:"Electronics" },{stock:50}]
    })