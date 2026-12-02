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
		$ver = wp_get_theme()->get( 'Version' );
		wp_enqueue_style( 'hosts365', get_theme_file_uri( 'assets/css/hosts365.css' ), array(), $ver );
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
