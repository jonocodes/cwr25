# Camp Winnarainbow Photo Gallery Designs

This project contains 8 distinct design concepts for the Camp Winnarainbow photo gallery. Each concept features a unique aesthetic, infinite scroll behavior, and a dedicated details view for photos.

## 🎨 Design Concepts

Click on any of the list files to view the gallery demo:

| Theme | List View | Description |
|-------|-----------|-------------|
| **Prism** | [`list_prism.html`](list_prism.html) | Clean, light theme with subtle rainbow gradient borders. |
| **Sky** | [`list_sky.html`](list_sky.html) | Playful, airy cloud theme with floating elements. |
| **Vibrant** | [`list_vibrant.html`](list_vibrant.html) | High-contrast, dark mode with neon accents and masonry layout. |
| **Pastel** | [`list_pastel.html`](list_pastel.html) | Soft, nostalgic postcard style with random pastel backgrounds. |
| **Canvas** | [`list_canvas.html`](list_canvas.html) | Minimalist art-gallery style layout. |
| **Bubble** | [`list_bubble.html`](list_bubble.html) | Fun, rounded UI with popping animations. |
| **Polaroid** | [`list_polaroid.html`](list_polaroid.html) | Scattered polaroid photos with handwritten-style captions. |
| **Gradient** | [`list_gradient.html`](list_gradient.html) | Immersive scrolling with a full-page shifting background gradient. |

## 🛠 Setup & Running

This project includes a `docker-compose.yaml` for easy local testing.

1.  **Start the server:**
    ```bash
    docker-compose up
    ```
2.  **View in Browser:**
    Open [http://localhost](http://localhost) and navigate to any of the files listed above (e.g., `http://localhost/list_sky.html`).

## 📁 File Structure

- `assets/` - Contains generated placeholder images.
- `list_*.html` - The main gallery views for each theme.
- `details_*.html` - The individual photo detail views corresponding to each theme.
- `docker-compose.yaml` - Static web server configuration.

## Initial design prompt

I am creating a photo gallery site where you can search through thousands of images. when you search you will see a gallery of photos. they are 250x250 thumbnails with infinite scroll.
this is for a fun summer camp that has "rainbow" in the name, so make the design fun and colorful. perhaps integrate rainbows.
but dont make it too tacky.
I want several html demos of different ideas
