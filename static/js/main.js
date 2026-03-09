// =============================================
// КИНОТЕАТР МИР — ГЛАВНЫЙ JS
// =============================================

document.addEventListener('DOMContentLoaded', () => {
	// ── Navbar scroll effect ──────────────────
	const navbar = document.querySelector('.navbar')
	if (navbar) {
		window.addEventListener('scroll', () => {
			navbar.classList.toggle('scrolled', window.scrollY > 50)
		})
	}

	// ── Hamburger / Mobile menu ───────────────
	const hamburger = document.querySelector('.hamburger')
	const mobileMenu = document.querySelector('.mobile-menu')
	if (hamburger && mobileMenu) {
		hamburger.addEventListener('click', () => {
			mobileMenu.classList.toggle('open')
			const spans = hamburger.querySelectorAll('span')
			if (mobileMenu.classList.contains('open')) {
				spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)'
				spans[1].style.opacity = '0'
				spans[2].style.transform = 'rotate(-45deg) translate(5px, -5px)'
			} else {
				spans[0].style.transform = ''
				spans[1].style.opacity = ''
				spans[2].style.transform = ''
			}
		})
		mobileMenu
			.querySelectorAll('a')
			.forEach(a =>
				a.addEventListener('click', () => mobileMenu.classList.remove('open')),
			)
	}

	// ── Active nav link ───────────────────────
	const currentPage = window.location.pathname.split('/').pop() || 'index.html'
	document.querySelectorAll('.nav-links a, .mobile-menu a').forEach(a => {
		const href = a.getAttribute('href')
		if (href && href.includes(currentPage)) a.classList.add('active')
	})

	// ── Filter buttons ────────────────────────
	document.querySelectorAll('.filter-btn').forEach(btn => {
		btn.addEventListener('click', function () {
			const group = this.closest('.filters, .date-tabs')
			if (group)
				group
					.querySelectorAll('.filter-btn, .date-tab')
					.forEach(b => b.classList.remove('active'))
			this.classList.add('active')
		})
	})

	document.querySelectorAll('.date-tab').forEach(tab => {
		tab.addEventListener('click', function () {
			this.closest('.date-tabs')
				.querySelectorAll('.date-tab')
				.forEach(t => t.classList.remove('active'))
			this.classList.add('active')
		})
	})

	// ── Seat selection ────────────────────────
	initSeatMap()

	// ── Payment method selection ──────────────
	document.querySelectorAll('.payment-method').forEach(m => {
		m.addEventListener('click', function () {
			document
				.querySelectorAll('.payment-method')
				.forEach(mm => mm.classList.remove('active'))
			this.classList.add('active')
		})
	})

	// ── Smooth scroll for anchors ─────────────
	document.querySelectorAll('a[href^="#"]').forEach(a => {
		a.addEventListener('click', e => {
			const target = document.querySelector(a.getAttribute('href'))
			if (target) {
				e.preventDefault()
				target.scrollIntoView({ behavior: 'smooth', block: 'start' })
			}
		})
	})

	// ── Intersection Observer for animations ──
	const observer = new IntersectionObserver(
		entries => {
			entries.forEach(entry => {
				if (entry.isIntersecting) {
					entry.target.style.opacity = '1'
					entry.target.style.transform = 'translateY(0)'
				}
			})
		},
		{ threshold: 0.1 },
	)

	document
		.querySelectorAll('.film-card, .session-card, .promo-card, .contact-card')
		.forEach(el => {
			el.style.opacity = '0'
			el.style.transform = 'translateY(20px)'
			el.style.transition = 'opacity 0.5s ease, transform 0.5s ease'
			observer.observe(el)
		})
})

// ── Seat Map Logic ────────────────────────────
function initSeatMap() {
	const seats = document.querySelectorAll('.seat:not(.taken)')
	const selectedDisplay = document.getElementById('selected-seats')
	const totalDisplay = document.getElementById('total-price')
	const proceedBtn = document.getElementById('proceed-btn')
	const selectedList = []

	const PRICE_STANDARD = 250
	const PRICE_VIP = 400

	seats.forEach(seat => {
		seat.addEventListener('click', function () {
			const seatId = this.dataset.seat
			const isVip = this.classList.contains('vip')
			const price = isVip ? PRICE_VIP : PRICE_STANDARD

			if (this.classList.contains('selected')) {
				this.classList.remove('selected')
				const idx = selectedList.indexOf(seatId)
				if (idx > -1) selectedList.splice(idx, 1)
			} else {
				if (selectedList.length >= 8) {
					showToast('Максимум 8 мест за раз', 'error')
					return
				}
				this.classList.add('selected')
				selectedList.push(seatId)
			}

			updateSeatSummary(selectedList)
		})
	})

	function updateSeatSummary(list) {
		if (!selectedDisplay || !totalDisplay) return

		if (list.length === 0) {
			selectedDisplay.textContent = 'Не выбраны'
			totalDisplay.textContent = '0 сом'
			if (proceedBtn) proceedBtn.disabled = true
		} else {
			selectedDisplay.textContent = list.join(', ')
			let total = 0
			list.forEach(seatId => {
				const el = document.querySelector(`[data-seat="${seatId}"]`)
				total += el && el.classList.contains('vip') ? 400 : 250
			})
			totalDisplay.textContent = total.toLocaleString('ru-RU') + ' сом'
			if (proceedBtn) {
				proceedBtn.disabled = false
				proceedBtn.href = `../pages/payment.html?seats=${list.join(',')}&total=${total}`
			}
		}
	}
}

// ── Toast notifications ───────────────────────
function showToast(message, type = 'info') {
	const existing = document.querySelector('.toast')
	if (existing) existing.remove()

	const toast = document.createElement('div')
	toast.className = 'toast'
	toast.style.cssText = `
    position: fixed; bottom: 2rem; right: 2rem;
    background: ${type === 'error' ? '#e8192c' : '#181818'};
    color: #fff; padding: 12px 20px;
    border-radius: 8px; font-size: 0.9rem;
    font-family: 'Montserrat', sans-serif;
    z-index: 9999; box-shadow: 0 8px 32px rgba(0,0,0,0.6);
    border: 1px solid ${type === 'error' ? '#e8192c' : '#2a2a2a'};
    animation: fadeInUp 0.3s ease;
  `
	toast.textContent = message
	document.body.appendChild(toast)
	setTimeout(() => toast.remove(), 3000)
}

// ── Payment form ──────────────────────────────
function initPaymentForm() {
	const form = document.getElementById('payment-form')
	if (!form) return

	const cardInput = document.getElementById('card-number')
	if (cardInput) {
		cardInput.addEventListener('input', function () {
			let val = this.value.replace(/\D/g, '').slice(0, 16)
			this.value = val.replace(/(.{4})/g, '$1 ').trim()
		})
	}

	const expiry = document.getElementById('expiry')
	if (expiry) {
		expiry.addEventListener('input', function () {
			let val = this.value.replace(/\D/g, '').slice(0, 4)
			if (val.length > 2) val = val.slice(0, 2) + '/' + val.slice(2)
			this.value = val
		})
	}

	const cvv = document.getElementById('cvv')
	if (cvv) {
		cvv.addEventListener('input', function () {
			this.value = this.value.replace(/\D/g, '').slice(0, 3)
		})
	}

	form.addEventListener('submit', function (e) {
		e.preventDefault()
		const btn = this.querySelector('[type="submit"]')
		btn.textContent = 'Обработка...'
		btn.disabled = true

		setTimeout(() => {
			window.location.href = 'ticket.html'
		}, 2000)
	})
}

document.addEventListener('DOMContentLoaded', initPaymentForm)
// Footer accordion on mobile
document.querySelectorAll('.footer-col .footer-title').forEach(title => {
	title.addEventListener('click', () => {
		const col = title.closest('.footer-col')
		const isOpen = col.classList.contains('open')
		// close all
		document
			.querySelectorAll('.footer-col')
			.forEach(c => c.classList.remove('open'))
		// open clicked if was closed
		if (!isOpen) col.classList.add('open')
	})
})
