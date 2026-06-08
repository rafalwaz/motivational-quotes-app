let activeCategory = null

async function loadCategories() {
	const res = await fetch('/api/categories')
	const categories = await res.json()

	const container = document.getElementById('categories')

	const allBtn = document.createElement('button')
	allBtn.className = 'category-btn active'
	allBtn.textContent = 'Wszystkie'
	allBtn.onclick = () => setCategory(null, allBtn)
	container.appendChild(allBtn)

	categories.forEach(cat => {
		const btn = document.createElement('button')
		btn.className = 'category-btn'
		btn.textContent = cat.name
		btn.onclick = () => setCategory(cat.id, btn)
		container.appendChild(btn)
	})
}

function setCategory(id, clickedBtn) {
	activeCategory = id
	document.querySelectorAll('.category-btn').forEach(b => b.classList.remove('active'))
	clickedBtn.classList.add('active')
	loadQuote()
}

async function loadQuote() {
	const card = document.getElementById('quote-card')
	card.classList.add('fade')

	const url = activeCategory ? `/api/quote/random?category=${activeCategory}` : '/api/quote/random'

	const res = await fetch(url)
	const quote = await res.json()

	setTimeout(() => {
		document.getElementById('quote-text').textContent = `"${quote.text}"`
		document.getElementById('quote-author').textContent = `-${quote.author}`
		document.getElementById('quote-category').textContent = quote.category
		card.classList.remove('fade')
	}, 400)
}

document.getElementById('next-btn').onclick = loadQuote

loadCategories()
loadQuote()
