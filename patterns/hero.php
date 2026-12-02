<?php
/**
 * Title: Home hero
 * Slug: hosts365/hero
 * Categories: hosts365
 */
$dash  = esc_url( get_theme_file_uri( 'assets/img/fleet-halo-dashboard.webp' ) );
$plant = esc_url( content_url( '/uploads/2026/12/PlantSafe-job-sheet-on-tablet.jpg' ) );
?>
<!-- wp:group {"align":"full","className":"h365-hero","style":{"spacing":{"padding":{"top":"var:preset|spacing|60","bottom":"var:preset|spacing|60"}}},"layout":{"type":"constrained"}} -->
<div class="wp-block-group alignfull h365-hero" style="padding-top:var(--wp--preset--spacing--60);padding-bottom:var(--wp--preset--spacing--60)">
<!-- wp:columns {"verticalAlignment":"center","align":"wide","style":{"spacing":{"blockGap":{"left":"4rem"}}}} -->
<div class="wp-block-columns alignwide are-vertically-aligned-center">
<!-- wp:column {"verticalAlignment":"center","width":"52%"} -->
<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:52%">
<!-- wp:paragraph {"className":"is-style-eyebrow"} -->
<p class="is-style-eyebrow">Web development studio · Sedgefield, County Durham</p>
<!-- /wp:paragraph -->
<!-- wp:heading {"level":1} -->
<h1 class="wp-block-heading">Websites and software that do real work.</h1>
<!-- /wp:heading -->
<!-- wp:paragraph {"textColor":"slate","fontSize":"large"} -->
<p class="has-slate-color has-text-color has-large-font-size">We design, build and look after websites for homes and small businesses, and bespoke web systems for companies, including our own compliance platforms, Fleet Halo and Plant Safe.</p>
<!-- /wp:paragraph -->
<!-- wp:buttons -->
<div class="wp-block-buttons"><!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="/contact/">Start a project →</a></div>
<!-- /wp:button -->
<!-- wp:button {"className":"is-style-outline"} -->
<div class="wp-block-button is-style-outline"><a class="wp-block-button__link wp-element-button" href="/work/">See what we've built</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons -->
</div>
<!-- /wp:column -->
<!-- wp:column {"verticalAlignment":"center","width":"48%"} -->
<div class="wp-block-column is-vertically-aligned-center" style="flex-basis:48%">
<!-- wp:group {"className":"h365-hero-art","layout":{"type":"default"}} -->
<div class="wp-block-group h365-hero-art">
<!-- wp:image {"sizeSlug":"full","linkDestination":"none","className":"h365-shot is-main"} -->
<figure class="wp-block-image size-full h365-shot is-main"><img src="<?php echo $dash; ?>" alt="Fleet Halo dashboard showing fleet availability, safety inspections, brake tests and defects" fetchpriority="high"/></figure>
<!-- /wp:image -->
<!-- wp:image {"sizeSlug":"full","linkDestination":"none","className":"h365-shot is-inset"} -->
<figure class="wp-block-image size-full h365-shot is-inset"><img src="<?php echo $plant; ?>" alt="Plant Safe job sheet on a tablet" loading="lazy"/></figure>
<!-- /wp:image -->
</div>
<!-- /wp:group -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->
</div>
<!-- /wp:group -->
