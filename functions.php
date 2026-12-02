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
