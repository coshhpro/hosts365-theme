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
		''              => 'Hosts365 builds websites, web apps and bespoke systems for businesses and individuals across the North East, including Fleet Halo, Plant Safe and Roam365.',
		'business'      => 'Websites, web apps and bespoke systems for businesses: designed, built and supported by Hosts365 in County Durham.',
		'home-personal' => 'Websites and online help for individuals, clubs and small projects, from a local North East web developer.',
		'products'      => 'Products built and run by Hosts365: Fleet Halo and Plant Safe compliance software, and Roam365 travel eSIMs with an iPhone app.',
		'roam365'       => 'Roam365 case study: a travel eSIM store and iPhone app with Apple Pay, customer accounts, top-ups and an affiliate programme, designed, built and run by Hosts365.',
		'work'          => 'Recent Hosts365 projects, including Roam365, Fleet Halo, Plant Safe, GBS247 and Linter Interiors.',
		'about'         => 'About Hosts365 Web Services Limited, a web development company based in Sedgefield, County Durham.',
		'contact'       => 'Start a project with Hosts365. Call 07356 071397 or email admin@hosts365.co.uk.',
		'our-plans'     => 'Hosts365 VPN plans: monthly, six-month and annual subscriptions with servers in dozens of countries.',
		'server-list'   => 'The full list of Hosts365 VPN server locations.',
		'web-design-durham'     => 'Web design, online shops and bespoke web apps in County Durham, from a Sedgefield developer you deal with directly. Websites built, hosted and looked after.',
		'web-design-teesside'   => 'Web design, ecommerce and web apps for Teesside businesses in Middlesbrough, Stockton, Hartlepool and Redcar, built and looked after by Hosts365.',
		'web-design-darlington' => 'Web design and bespoke web systems for Darlington businesses, from sole traders to transport and engineering firms. Built and looked after by Hosts365.',
		'wireguard'             => 'WireGuard VPN from Hosts365: fast, modern encryption included with every plan. Download the app for Windows, Mac, iPhone, Android or Fire TV, or use the official WireGuard app.',
		'vpn-for-business'      => 'A VPN for small businesses, set up for you by Hosts365 in County Durham. Keep logins, email and customer details safe on public Wi-Fi. WireGuard, 96 servers, no logs.',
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
				'telephone'   => '+447356071397',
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
				'sameAs'      => array( 'https://fleet-halo.co.uk', 'https://plant-safe.co.uk', 'https://roam365.co.uk' ),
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
		$fields['h365_human'] = '';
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
		$reason = hosts365_spam_reason();
		if ( $reason ) {
			if ( $submission && method_exists( $submission, 'add_spam_log' ) ) {
				$submission->add_spam_log( array( 'agent' => 'hosts365', 'reason' => $reason ) );
			}
			hosts365_log_blocked( $reason );
			return true;
		}
		return false;
	},
	10,
	2
);

/**
 * Why a contact-form submission looks like spam ('' if it looks genuine).
 */
function hosts365_spam_reason() {
	// phpcs:disable WordPress.Security.NonceVerification.Missing -- CF7 handles the request; these are read-only checks.
	$get  = function ( $k ) {
		return isset( $_POST[ $k ] ) ? trim( (string) wp_unslash( $_POST[ $k ] ) ) : null;
	};
	$hp      = $get( 'h365_website' );
	$ts      = (string) $get( 'h365_ts' );
	$human   = (string) $get( 'h365_human' );
	$name    = (string) $get( 'your-name' );
	$company = (string) $get( 'your-company' );
	$email   = strtolower( (string) $get( 'your-email' ) );
	$msg     = (string) $get( 'your-message' );
	// phpcs:enable
	$parts = explode( '.', $ts );
	$all   = $name . ' ' . $company . ' ' . $msg;

	if ( null === $hp ) {
		return 'Honeypot field missing';
	}
	if ( '' !== $hp ) {
		return 'Honeypot field filled in';
	}
	if ( 2 !== count( $parts ) || ! hash_equals( hosts365_form_sig( $parts[0] ), $parts[1] ) ) {
		return 'Missing or forged form timestamp';
	}
	$age = time() - (int) $parts[0];
	if ( $age < 5 ) {
		return 'Sent too quickly after the page loaded';
	}
	if ( $age > 2 * DAY_IN_SECONDS ) {
		return 'Form page was more than 2 days old';
	}
	// Real visitors' browsers fill this in when they click, tap or type on the page.
	if ( ! hash_equals( hosts365_form_sig( 'human' . $parts[0] ), $human ) ) {
		return 'No sign of a real person using the page';
	}
	if ( preg_match_all( '#https?://|www\.|\[url|<a\s#i', $msg ) > 1 ) {
		return 'Links in the message';
	}
	if ( preg_match( '#https?://|www\.|\.(com|ru|xyz|top|info)\b|@#i', $name . ' ' . $company ) ) {
		return 'Link or email address in the name or company';
	}
	if ( preg_match( '/[\x{0400}-\x{04FF}\x{4E00}-\x{9FFF}\x{3040}-\x{30FF}\x{AC00}-\x{D7AF}\x{0E00}-\x{0E7F}]/u', $all ) ) {
		return 'Non-Latin script typical of spam';
	}
	if ( mb_strlen( preg_replace( '/\s+/', '', $msg ) ) < 15 ) {
		return 'Message too short';
	}
	if ( '' !== $name && strtolower( $name ) === strtolower( $company ) && preg_match( '/^[a-z]{6,}$/i', $name ) ) {
		return 'Random name and company';
	}
	$phrases = array(
		'backlink', 'link building', 'guest post', 'first page of google', 'page 1 of google', 'rank your website',
		'increase your traffic', 'website traffic', 'domain authority', 'seo services', 'seo package', 'seo audit for',
		'white label', 'whitelabel', 'outsourc', 'virtual assistant', 'lead generation', 'leads for your business',
		'app development company', 'offshore', 'crypto', 'bitcoin', 'forex', 'casino', 'betting', 'viagra', 'cialis',
		'loan offer', 'business loan', 'merchant cash', 'unsubscribe', 'opt out', 'opt-out', 'not interested? reply',
		'reply stop', 'this is not spam', 'explainer video', 'animated video', 'video for your website',
		'google maps ranking', 'gmb ranking', 'reviews for your business', 'buy reviews', 'social media followers',
		'whatsapp me at', 'telegram', 'aged domain', 'expired domain', 'dofollow', 'web traffic', 'ai chatbot for your website',
		'i came across your website', 'i was checking your website', 'i noticed your website', 'your website is not ranking',
		'your website could', 'redesign your website at', 'mailing list of', 'email list', 'database of contacts',
	);
	$lower = strtolower( $all );
	foreach ( $phrases as $ph ) {
		if ( false !== strpos( $lower, $ph ) ) {
			return 'Sales-pitch phrase: ' . $ph;
		}
	}
	$bad_domains = array( 'mailinator.', 'guerrillamail.', 'yopmail.', 'tempmail', 'temp-mail.', '10minutemail.', 'sharklasers.', 'trashmail.', 'getnada.', 'dispostable.', 'maildrop.' );
	foreach ( $bad_domains as $d ) {
		if ( false !== strpos( $email, $d ) ) {
			return 'Disposable email address';
		}
	}
	// No more than 3 enquiries an hour from one connection.
	$ip  = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	$key = 'h365_rate_' . md5( $ip );
	$n   = (int) get_transient( $key );
	set_transient( $key, $n + 1, HOUR_IN_SECONDS );
	if ( $n >= 3 ) {
		return 'More than 3 enquiries in an hour from one connection';
	}
	return '';
}

/**
 * Keep the last 100 blocked enquiries so genuine ones caught by mistake can be found
 * (Tools › Blocked enquiries in wp-admin).
 */
function hosts365_log_blocked( $reason ) {
	// phpcs:disable WordPress.Security.NonceVerification.Missing
	$f = function ( $k ) {
		return isset( $_POST[ $k ] ) ? sanitize_textarea_field( wp_unslash( $_POST[ $k ] ) ) : '';
	};
	$entry = array(
		'time'    => time(),
		'reason'  => $reason,
		'name'    => $f( 'your-name' ),
		'company' => $f( 'your-company' ),
		'email'   => $f( 'your-email' ),
		'phone'   => $f( 'your-phone' ),
		'type'    => $f( 'project-type' ),
		'message' => mb_substr( $f( 'your-message' ), 0, 2000 ),
	);
	// phpcs:enable
	$log = get_option( 'hosts365_blocked_enquiries', array() );
	array_unshift( $log, $entry );
	update_option( 'hosts365_blocked_enquiries', array_slice( $log, 0, 100 ), false );
}

add_action(
	'admin_menu',
	function () {
		add_management_page(
			'Blocked enquiries',
			'Blocked enquiries',
			'manage_options',
			'hosts365-blocked',
			function () {
				$log = get_option( 'hosts365_blocked_enquiries', array() );
				echo '<div class="wrap"><h1>Blocked enquiries</h1><p>Contact-form messages the spam filter stopped (the latest 100). If a genuine customer appears here, reply to them directly and tell Hosts365 support so the filter can be adjusted.</p>';
				if ( ! $log ) {
					echo '<p><em>Nothing blocked yet.</em></p></div>';
					return;
				}
				echo '<table class="widefat striped"><thead><tr><th style="width:130px">When</th><th style="width:220px">Reason</th><th style="width:220px">From</th><th>Message</th></tr></thead><tbody>';
				foreach ( $log as $e ) {
					printf(
						'<tr><td>%s</td><td>%s</td><td>%s<br>%s<br>%s</td><td>%s</td></tr>',
						esc_html( wp_date( 'j M Y H:i', $e['time'] ) ),
						esc_html( $e['reason'] ),
						esc_html( trim( $e['name'] . ( $e['company'] ? ' (' . $e['company'] . ')' : '' ) ) ),
						esc_html( $e['email'] ),
						esc_html( $e['phone'] ),
						nl2br( esc_html( $e['message'] ) )
					);
				}
				echo '</tbody></table></div>';
			}
		);
	}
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

/**
 * Contact form: a real visitor's click, tap or keypress fills in the "human" token.
 * Most spam bots post the form without running the page's scripts, so they never get it.
 */
add_action(
	'wp_footer',
	function () {
		if ( ! function_exists( 'wpcf7' ) ) {
			return;
		}
		?>
		<script>
		(function () {
			var done = false;
			function arm() {
				if (done) return; done = true;
				document.querySelectorAll('form.wpcf7-form').forEach(function (f) {
					var ts = f.querySelector('input[name="h365_ts"]'), h = f.querySelector('input[name="h365_human"]');
					if (!ts || !h) return;
					var t = ts.value.split('.')[0];
					fetch('<?php echo esc_url( rest_url( 'hosts365/v1/human' ) ); ?>?t=' + encodeURIComponent(t), {credentials: 'same-origin'})
						.then(function (r) { return r.json(); }).then(function (d) { if (d && d.h) h.value = d.h; });
				});
			}
			['pointerdown', 'keydown', 'touchstart', 'focusin'].forEach(function (ev) {
				document.addEventListener(ev, arm, {once: true, passive: true, capture: true});
			});
		})();
		</script>
		<?php
	},
	50
);
add_action(
	'rest_api_init',
	function () {
		register_rest_route(
			'hosts365/v1',
			'/human',
			array(
				'methods'             => 'GET',
				'permission_callback' => '__return_true',
				'callback'            => function ( $req ) {
					$t = (int) $req->get_param( 't' );
					if ( $t < time() - 2 * DAY_IN_SECONDS || $t > time() + 60 ) {
						return new WP_REST_Response( array( 'h' => '' ), 200 );
					}
					$res = new WP_REST_Response( array( 'h' => hosts365_form_sig( 'human' . $t ) ), 200 );
					$res->header( 'Cache-Control', 'no-store' );
					return $res;
				},
			)
		);
	}
);

/**
 * Christmas 2026 VPN sale: 15% off the first payment, applied automatically
 * (coupon XMAS15, limited to one payment) until the end of Christmas Day.
 * Everything here switches itself off after the deadline.
 */
function hosts365_xmas_sale_on() {
	return time() < strtotime( '2026-12-26 00:00:00 Europe/London' );
}
add_action(
	'woocommerce_before_calculate_totals',
	function ( $cart ) {
		if ( is_admin() && ! wp_doing_ajax() ) {
			return;
		}
		if ( ! hosts365_xmas_sale_on() || ! $cart || $cart->has_discount( 'xmas15' ) ) {
			return;
		}
		static $busy = false;
		if ( $busy ) {
			return;
		}
		foreach ( $cart->get_cart() as $item ) {
			if ( in_array( (int) $item['product_id'], array( 21978, 22099, 22102 ), true ) ) {
				$busy = true;
				$cart->apply_coupon( 'xmas15' );
				$busy = false;
				break;
			}
		}
	},
	5
);
add_filter(
	'the_content',
	function ( $content ) {
		if ( ! hosts365_xmas_sale_on() || ! is_page( array( 'our-plans', 'wireguard', 'vpn-for-business' ) ) || ! in_the_loop() ) {
			return $content;
		}
		$banner = '<div class="h365-xmas alignwide"><span class="h365-xmas__tag">Christmas sale</span>'
			. '<strong>15% off your first payment on every VPN plan</strong> until Christmas Day. '
			. 'Monthly <b>£4.24</b> <s>£4.99</s> · 6 months <b>£21.24</b> <s>£24.99</s> · Annual <b>£33.99</b> <s>£39.99</s>. '
			. 'Applied automatically at checkout.'
			. ( is_page( 'our-plans' ) ? '' : ' <a href="/our-plans/#plans">Choose a plan →</a>' )
			. '</div>';
		return $banner . $content;
	},
	20
);

/**
 * VPN orders: logins are created automatically, so mark paid orders that only
 * contain VPN plans as Completed instead of leaving them on Processing.
 */
add_filter(
	'woocommerce_payment_complete_order_status',
	function ( $status, $order_id, $order = null ) {
		$order = $order ? $order : wc_get_order( $order_id );
		if ( ! $order || 'processing' !== $status ) {
			return $status;
		}
		$vpn = array( 21978, 22099, 22102 );
		$items = $order->get_items();
		if ( ! $items ) {
			return $status;
		}
		foreach ( $items as $item ) {
			if ( ! in_array( (int) $item->get_product_id(), $vpn, true ) ) {
				return $status;
			}
		}
		return 'completed';
	},
	10,
	3
);
