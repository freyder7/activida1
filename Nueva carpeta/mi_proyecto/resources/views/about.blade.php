@extends('layouts.app')

@section('title', 'About - Mi Proyecto')

@section('about-active', 'active')

@section('content')
<div class="row">
    <div class="col-12">
        <h1 class="display-4">Acerca de Nosotros</h1>
        <p class="lead">Conoce más sobre nuestro proyecto y equipo.</p>
        <hr class="my-4">
        <p>About page content goes here.</p>
        <div class="row">
            <div class="col-md-6">
                <h3>Nuestra Misión</h3>
                <p>Desarrollar aplicaciones web modernas y eficientes utilizando las mejores tecnologías disponibles.</p>
            </div>
            <div class="col-md-6">
                <h3>Nuestro Equipo</h3>
                <p>Un equipo apasionado por la tecnología y el desarrollo de software.</p>
            </div>
        </div>
    </div>
</div>
@endsection
