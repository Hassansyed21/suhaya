/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: { extend: { colors: { suhaya: { ink: '#393b31', sage: '#84937d', clay: '#c98270', cream: '#f8f5ef', mist: '#e9ede5' } }, fontFamily: { sans: ['DM Sans', 'sans-serif'], display: ['Playfair Display', 'serif'] } } },
  plugins: [],
}