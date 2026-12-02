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
