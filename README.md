# Full Stack Developer Portfolio

A stunning, modern portfolio website for full-stack developers featuring smooth animations, responsive design, and interactive elements.

## Features

- **Modern Design**: Clean, professional design with gradient accents and smooth animations
- **Fully Responsive**: Optimized for all devices from mobile to desktop
- **Interactive Elements**:
  - Animated statistics counter
  - Skill bars with progress animations
  - 3D tilt effect on project cards
  - Custom cursor with interactive feedback
  - Smooth scroll navigation
  - Parallax effects
- **Sections**:
  - Hero section with animated code window
  - About section with statistics
  - Skills section with categorized technical skills
  - Projects showcase with 6 featured projects
  - Contact form with social links
- **Performance Optimized**: Fast loading with CSS animations and minimal dependencies

## Technologies Used

- HTML5
- CSS3 (Grid, Flexbox, Animations)
- Vanilla JavaScript
- Font Awesome Icons

## Getting Started

### Prerequisites

- A modern web browser (Chrome, Firefox, Safari, Edge)
- Optional: A local web server for testing

### Installation

1. Clone or download this repository
2. Open the `index.html` file in your web browser

Or use a local server:

```bash
# Using Python 3
python -m http.server 8000

# Using Node.js http-server
npx http-server

# Using PHP
php -S localhost:8000
```

Then navigate to `http://localhost:8000` in your browser.

## Customization

### Personal Information

Edit the following in `index.html`:

1. **Hero Section** (lines 26-48): Update your name and tagline
2. **About Section** (lines 54-77): Add your bio and update statistics
3. **Skills Section** (lines 80-180): Modify skills and proficiency levels
4. **Projects Section** (lines 183-281): Replace with your actual projects
5. **Contact Section** (lines 284-330): Update email, phone, and location

### Profile Image

Replace the icon placeholder in the About section:
- Update line 58 with an `<img>` tag pointing to your photo:
  ```html
  <img src="your-photo.jpg" alt="Your Name">
  ```

### Project Images

Add project screenshots by replacing the gradient backgrounds:
```html
<div class="project-image" style="background: url('project-screenshot.jpg') center/cover;">
```

### Colors

Customize the color scheme in `styles.css` (lines 10-21):
```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #8b5cf6;
    --accent-color: #ec4899;
    /* ... modify other colors */
}
```

### Social Links

Update social media URLs in `index.html` (lines 318-322):
```html
<a href="https://github.com/yourusername"><i class="fab fa-github"></i></a>
<a href="https://linkedin.com/in/yourusername"><i class="fab fa-linkedin"></i></a>
```

## Contact Form Integration

The contact form currently displays a success message. To make it functional:

1. **Using FormSpree**:
   ```html
   <form action="https://formspree.io/f/your-form-id" method="POST">
   ```

2. **Using EmailJS**:
   - Sign up at [EmailJS](https://www.emailjs.com/)
   - Add their SDK and configure in `script.js`

3. **Using a Backend**:
   - Create an API endpoint to handle form submissions
   - Update the form handler in `script.js` (lines 186-227)

## Deployment

### GitHub Pages

1. Push your code to a GitHub repository
2. Go to Settings > Pages
3. Select your branch and save
4. Your site will be live at `https://yourusername.github.io/repository-name`

### Vercel

1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` in the project directory
3. Follow the prompts

### Netlify

1. Drag and drop your folder to [Netlify Drop](https://app.netlify.com/drop)
2. Or connect your Git repository for continuous deployment

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Performance Tips

- Optimize images before adding them (use WebP format when possible)
- Consider lazy loading for project images
- Minify CSS and JavaScript for production
- Use a CDN for Font Awesome (already included)

## License

This project is open source and available for personal and commercial use.

## Credits

- Icons: [Font Awesome](https://fontawesome.com/)
- Fonts: System fonts for optimal performance

## Support

For issues or questions, please open an issue in the repository.

---

Built with passion and code. Made for developers who want to stand out.
