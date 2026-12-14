async function copy(text, status) {
  try {
    await navigator.clipboard.writeText(text)
    status.textContent = 'تم النسخ ✓'
  } catch {
    status.textContent = 'انسخ يدوياً: ' + text
  }
}
for (const link of document.querySelectorAll('.get')) {
  const thanks = link.closest('.hero').querySelector('.thanks')
  link.onclick = () => { thanks.hidden = false }
  const share = thanks.querySelector('.share')
  share.onclick = async () => {
    const url = new URL(share.dataset.path, location.origin).href
    if (navigator.share) {
      try {
        await navigator.share({title: link.closest('.hero').querySelector('h1,h2').textContent, url})
        return
      } catch (error) {
        if (error.name === 'AbortError') return
      }
    }
    await copy(url, thanks.querySelector('.status'))
  }
}
for (const item of document.querySelectorAll('.commands span')) {
  document.querySelector('#hint').hidden = false
  const button = document.createElement('button')
  button.textContent = item.textContent
  button.onclick = () => copy(button.textContent, document.querySelector('#notice'))
  item.replaceWith(button)
}
