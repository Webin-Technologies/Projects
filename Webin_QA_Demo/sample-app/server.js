const express = require("express");
const app = express();
const port = Number(process.env.PORT || 3100);
app.use(express.json());
let products = [
  { id: 101, name: "Demo Wireless Headphones", price: 2499, stock: 12 },
  { id: 102, name: "Demo Mechanical Keyboard", price: 3999, stock: 8 },
  { id: 103, name: "Demo USB-C Hub", price: 1599, stock: 20 }
];
let nextId = 104;
app.get("/health", (_req, res) => res.json({ status: "UP", service: "webin-qa-demo", synthetic: true }));
app.get("/api/products", (_req, res) => res.json(products));
app.get("/api/products/:id", (req, res) => {
  const item = products.find(p => p.id === Number(req.params.id));
  return item ? res.json(item) : res.status(404).json({ error: "Product not found" });
});
app.post("/api/products", (req, res) => {
  const { name, price, stock = 0 } = req.body || {};
  if (typeof name !== "string" || !name.trim() || !Number.isFinite(price) || price <= 0 || !Number.isInteger(stock) || stock < 0) {
    return res.status(400).json({ error: "name, positive price and non-negative integer stock are required" });
  }
  const item = { id: nextId++, name: name.trim(), price, stock };
  products.push(item);
  return res.status(201).json(item);
});
app.get("/", (_req, res) => res.type("html").send(`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Webin Demo Store</title><style>body{font:16px Arial;margin:40px auto;max-width:850px;padding:0 18px;color:#202938}header{border-bottom:1px solid #ddd;padding-bottom:12px}.product{border:1px solid #ddd;border-radius:8px;padding:14px;margin:12px 0;display:flex;justify-content:space-between;gap:12px}.muted{color:#667085}button{padding:8px 12px;cursor:pointer}</style></head><body><header><h1>Webin Demo Store</h1><p class="muted">Synthetic QA training application</p></header><main><h2>Products</h2><p id="message" aria-live="polite"></p><section id="products"></section></main><script>async function load(){const r=await fetch('/api/products');const items=await r.json();const container=document.querySelector('#products');container.replaceChildren();items.forEach(p=>{const article=document.createElement('article');article.className='product';article.dataset.testid='product-'+p.id;const details=document.createElement('div');const name=document.createElement('strong');name.textContent=p.name;const info=document.createElement('p');info.textContent='₹'+p.price+' · Stock: '+p.stock;const button=document.createElement('button');button.type='button';button.dataset.id=String(p.id);button.setAttribute('aria-label','Add '+p.name+' to cart');button.textContent='Add to cart';button.addEventListener('click',()=>document.querySelector('#message').textContent='Added '+p.id+' to demo cart');details.append(name,info);article.append(details,button);container.append(article)});}load();</script></body></html>`));
app.use((err, _req, res, _next) => {
  if (err instanceof SyntaxError && err.status === 400 && Object.prototype.hasOwnProperty.call(err, "body")) {
    return res.status(400).json({ error: "Malformed JSON request body" });
  }
  console.error(err);
  return res.status(500).json({ error: "Internal server error" });
});
app.listen(port, "0.0.0.0", () => console.log(`Webin QA demo listening on ${port}`));
