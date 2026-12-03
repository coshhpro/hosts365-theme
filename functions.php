<?php
/**
 * Hosts365 theme setup.
 *
 * @package Hosts365
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'wp_enqueue_scripts',
	function () {
		// Version from the file's modified time, so every deploy busts browser caches.
		$ver = (string) filemtime( get_theme_file_path( 'assets/css/hosts365.css' ) );
		wp_enqueue_style( 'hosts365', get_theme_file_uri( 'assets/css/hosts365.css' ), array(), $ver );

		// Fallback for builds uploaded without the self-hosted font files.
		if ( ! file_exists( get_theme_file_path( 'assets/fonts/inter-var.woff2' ) ) ) {
			wp_enqueue_style( 'hosts365-fonts', 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap', array(), null );
		}
	}
);

add_action(
	'after_setup_theme',
	function () {
		add_editor_style( 'assets/css/hosts365.css' );
		remove_theme_support( 'core-block-patterns' );
	}
);

add_action(
	'init',
	function () {
		register_block_pattern_category( 'hosts365', array( 'label' => __( 'Hosts365', 'hosts365' ) ) );
	}
);

/**
 * Permanent redirects from the old site's addresses.
 */
add_action(
	'template_redirect',
	function () {
		$map  = array(
			'privacy-policy-page' => '/privacy-policy/',
			'about-us-01'         => '/about/',
			'contact-2'           => '/contact/',
			'contact-3'           => '/contact/',
			'pricing-page'        => '/contact/',
			'service-01'          => '/business/',
			'team-01'             => '/about/',
			'two-columns'         => '/',
			'sample-page-2'       => '/',
			'faq'                 => '/contact/',
			'server-list-2'       => '/server-list/',
		);
		$path = trim( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ), '/' );
		if ( isset( $map[ $path ] ) ) {
			wp_safe_redirect( home_url( $map[ $path ] ), 301, 'Hosts365' );
			exit;
		}
	},
	1
);

/**
 * Brand the WordPress log-in screen with the Hosts365 logo.
 */
add_action(
	'login_enqueue_scripts',
	function () {
		$logo = get_theme_file_uri( 'assets/brand/hosts365-logo.svg' );
		?>
		<style>
			body.login { background: #F8FAFC; }
			#login h1 a { background-image: url('<?php echo esc_url( $logo ); ?>'); background-size: contain; background-position: center; width: 240px; height: 56px; }
			.login .button-primary { background: #2347E0; border-color: #2347E0; }
			.login .button-primary:hover, .login .button-primary:focus { background: #1A35AD; border-color: #1A35AD; }
			.login #nav a, .login #backtoblog a { color: #475569; }
		</style>
		<?php
	}
);
add_filter( 'login_headerurl', fn() => home_url( '/' ) );
add_filter( 'login_headertext', fn() => 'Hosts365' );

/**
 * Search: page descriptions, social sharing tags and business details for Google.
 */
function hosts365_meta_description() {
	$map = array(
		''              => 'Hosts365 builds websites, web apps and bespoke systems for businesses and individuals across the North East, including Fleet Halo and Plant Safe.',
		'business'      => 'Websites, web apps and bespoke systems for businesses: designed, built and supported by Hosts365 in County Durham.',
		'home-personal' => 'Websites and online help for individuals, clubs and small projects, from a local North East web developer.',
		'products'      => 'Fleet Halo and Plant Safe: software from Hosts365 for fleet compliance, plant inspections and maintenance records.',
		'work'          => 'Recent Hosts365 projects, including Fleet Halo, Plant Safe and Linter Interiors.',
		'about'         => 'About Hosts365 Web Services Limited, a web development company based in Sedgefield, County Durham.',
		'contact'       => 'Start a project with Hosts365. Call 07356 053702 or email admin@hosts365.co.uk.',
		'our-plans'     => 'Hosts365 VPN plans: monthly, six-month and annual subscriptions with servers in dozens of countries.',
		'server-list'   => 'The full list of Hosts365 VPN server locations.',
		'web-design-durham'     => 'Web design, online shops and bespoke web apps in County Durham, from a Sedgefield developer you deal with directly. Websites built, hosted and looked after.',
		'web-design-teesside'   => 'Web design, ecommerce and web apps for Teesside businesses in Middlesbrough, Stockton, Hartlepool and Redcar, built and looked after by Hosts365.',
		'web-design-darlington' => 'Web design and bespoke web systems for Darlington businesses, from sole traders to transport and engineering firms. Built and looked after by Hosts365.',
		'insights'              => 'Practical guides from Hosts365 on websites, getting found on Google, and compliance software for fleets and engineering sites.',
	);
	if ( is_front_page() ) {
		return $map[''];
	}
	if ( is_page() ) {
		$slug = get_post_field( 'post_name', get_queried_object_id() );
		if ( isset( $map[ $slug ] ) ) {
			return $map[ $slug ];
		}
		$excerpt = wp_strip_all_tags( get_the_excerpt( get_queried_object_id() ) );
		return $excerpt ? wp_trim_words( $excerpt, 28, '…' ) : '';
	}
	return '';
}

add_action(
	'wp_head',
	function () {
		$desc  = hosts365_meta_description();
		$title = wp_get_document_title();
		$url   = is_front_page() ? home_url( '/' ) : get_permalink();
		$img   = get_theme_file_uri( 'assets/brand/hosts365-logo.png' );
		if ( $desc ) {
			printf( "<meta name=\"description\" content=\"%s\">\n", esc_attr( $desc ) );
		}
		printf( "<meta property=\"og:type\" content=\"website\">\n<meta property=\"og:site_name\" content=\"Hosts365\">\n<meta property=\"og:title\" content=\"%s\">\n<meta property=\"og:url\" content=\"%s\">\n<meta property=\"og:image\" content=\"%s\">\n<meta name=\"twitter:card\" content=\"summary_large_image\">\n", esc_attr( $title ), esc_url( $url ), esc_url( $img ) );
		if ( $desc ) {
			printf( "<meta property=\"og:description\" content=\"%s\">\n", esc_attr( $desc ) );
		}
		if ( is_front_page() || is_page( array( 'about', 'contact', 'web-design-durham', 'web-design-teesside', 'web-design-darlington' ) ) ) {
			$data = array(
				'@context'    => 'https://schema.org',
				'@type'       => 'ProfessionalService',
				'name'        => 'Hosts365 Web Services Limited',
				'alternateName' => 'Hosts365',
				'url'         => home_url( '/' ),
				'logo'        => $img,
				'image'       => $img,
				'description' => hosts365_meta_description() ?: 'Websites, web apps and bespoke systems.',
				'telephone'   => '+447356053702',
				'email'       => 'admin@hosts365.co.uk',
				'address'     => array(
					'@type'           => 'PostalAddress',
					'streetAddress'   => '26 Saddler Drive',
					'addressLocality' => 'Sedgefield',
					'addressRegion'   => 'County Durham',
					'postalCode'      => 'TS21 2BF',
					'addressCountry'  => 'GB',
				),
				'areaServed'  => array( 'North East England', 'United Kingdom' ),
				'identifier'  => array( '@type' => 'PropertyValue', 'propertyID' => 'Companies House', 'value' => '13180746' ),
				'sameAs'      => array( 'https://fleet-halo.co.uk', 'https://plant-safe.co.uk' ),
			);
			echo '<script type="application/ld+json">' . wp_json_encode( $data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "</script>\n";
		}
	},
	2
);

// Keep shop utility pages and user archives out of the sitemap.
add_filter(
	'wp_sitemaps_add_provider',
	fn( $provider, $name ) => 'users' === $name ? false : $provider,
	10,
	2
);
add_filter(
	'wp_sitemaps_posts_query_args',
	function ( $args, $post_type ) {
		if ( 'page' === $post_type && function_exists( 'wc_get_page_id' ) ) {
			$args['post__not_in'] = array_filter( array( wc_get_page_id( 'cart' ), wc_get_page_id( 'checkout' ), wc_get_page_id( 'myaccount' ), wc_get_page_id( 'shop' ) ) );
		}
		return $args;
	},
	10,
	2
);

/**
 * Contact form spam protection (Contact Form 7), invisible to real visitors:
 * 1. Honeypot: a hidden field people never see; bots that fill it are rejected.
 * 2. Timing: a signed timestamp; forms sent within 3 seconds of loading, or with
 *    a missing/forged/very old timestamp, are rejected.
 * 3. Link stuffing: messages with more than 2 web links are rejected.
 * Rejected messages are not emailed; the sender sees CF7's standard error.
 */
function hosts365_form_sig( $t ) {
	return substr( hash_hmac( 'sha256', (string) $t, wp_salt( 'nonce' ) ), 0, 16 );
}
add_filter(
	'wpcf7_form_hidden_fields',
	function ( $fields ) {
		$t                  = time();
		$fields['h365_ts'] = $t . '.' . hosts365_form_sig( $t );
		return $fields;
	}
);
add_filter(
	'wpcf7_form_elements',
	function ( $html ) {
		return $html . '<div class="h365-hp" aria-hidden="true"><label>Leave this field empty <input type="text" name="h365_website" value="" tabindex="-1" autocomplete="off"></label></div>';
	}
);
add_filter(
	'wpcf7_spam',
	function ( $spam, $submission = null ) {
		if ( $spam ) {
			return $spam;
		}
		$reason = '';
		// phpcs:disable WordPress.Security.NonceVerification.Missing -- CF7 handles the request; these are read-only checks.
		$hp  = isset( $_POST['h365_website'] ) ? trim( wp_unslash( $_POST['h365_website'] ) ) : null;
		$ts  = isset( $_POST['h365_ts'] ) ? sanitize_text_field( wp_unslash( $_POST['h365_ts'] ) ) : '';
		$msg = isset( $_POST['your-message'] ) ? wp_unslash( $_POST['your-message'] ) : '';
		// phpcs:enable
		$parts = explode( '.', $ts );
		if ( null === $hp ) {
			$reason = 'Honeypot field missing';
		} elseif ( '' !== $hp ) {
			$reason = 'Honeypot field filled in';
		} elseif ( 2 !== count( $parts ) || ! hash_equals( hosts365_form_sig( $parts[0] ), $parts[1] ) ) {
			$reason = 'Missing or forged form timestamp';
		} elseif ( time() - (int) $parts[0] < 3 ) {
			$reason = 'Sent too quickly after the page loaded';
		} elseif ( time() - (int) $parts[0] > 2 * DAY_IN_SECONDS ) {
			$reason = 'Form page was more than 2 days old';
		} elseif ( preg_match_all( '#https?://|www\.#i', $msg ) > 2 ) {
			$reason = 'Too many links in the message';
		}
		if ( $reason ) {
			if ( $submission && method_exists( $submission, 'add_spam_log' ) ) {
				$submission->add_spam_log( array( 'agent' => 'hosts365', 'reason' => $reason ) );
			}
			return true;
		}
		return false;
	},
	10,
	2
);

// Contact Form 7: don't wrap our form markup in auto <p>/<br> tags.
add_filter( 'wpcf7_autop_or_not', '__return_false' );

/**
 * Enquiry form: when "Simple budget website" is picked, point people to Next Day Website.
 */
add_action(
	'wp_footer',
	function () {
		if ( ! is_page( 'contact' ) ) {
			return;
		}
		?>
		<script>
		document.addEventListener('change', function (e) {
			if (!e.target.matches('input[name="project-type"]')) return;
			var note = document.querySelector('.h365-ndw-note');
			if (note) note.classList.toggle('is-on', e.target.value === 'Simple budget website');
		});
		</script>
		<?php
	}
);

/**
 * Insights articles: description from the excerpt, plus Article details for search and AI tools.
 */
add_action(
	'wp_head',
	function () {
		if ( ! is_singular( 'post' ) ) {
			return;
		}
		$id   = get_queried_object_id();
		$desc = wp_strip_all_tags( get_the_excerpt( $id ) );
		if ( $desc ) {
			printf( "<meta name=\"description\" content=\"%s\">\n<meta property=\"og:description\" content=\"%s\">\n", esc_attr( $desc ), esc_attr( $desc ) );
		}
		$data = array(
			'@context'      => 'https://schema.org',
			'@type'         => 'Article',
			'headline'      => get_the_title( $id ),
			'description'   => $desc,
			'datePublished' => get_the_date( 'c', $id ),
			'dateModified'  => get_the_modified_date( 'c', $id ),
			'mainEntityOfPage' => get_permalink( $id ),
			'author'        => array( '@type' => 'Person', 'name' => 'Ken Waugh' ),
			'publisher'     => array( '@type' => 'Organization', 'name' => 'Hosts365 Web Services Limited', 'logo' => array( '@type' => 'ImageObject', 'url' => get_theme_file_uri( 'assets/brand/hosts365-logo.png' ) ) ),
		);
		echo '<script type="application/ld+json">' . wp_json_encode( $data, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . "</script>\n";
	},
	3
);
