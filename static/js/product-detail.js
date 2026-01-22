const preview = document.getElementById("galleryPreview");

function showImage(src) {
  preview.innerHTML = `<img src="${src}">`;
}

function showVideo(src) {
  preview.innerHTML = `
    <video controls autoplay>
      <source src="${src}" type="video/mp4">
    </video>
  `;
}
