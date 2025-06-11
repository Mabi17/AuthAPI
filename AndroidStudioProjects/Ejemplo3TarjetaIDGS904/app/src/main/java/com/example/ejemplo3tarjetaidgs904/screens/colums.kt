package com.example.ejemplo3tarjetaidgs904.screens

import androidx.compose.foundation.layout.Column
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import com.example.ejemplo3tarjetaidgs904.PersonajesTarjeta

@Composable
fun PersonajesTexto(personaje: PersonajesTarjeta){
    Column {
        Personaje(personaje.nombre, MaterialTheme.colorScheme.primary, MaterialTheme.typography.titleLarge)
        Personaje(personaje.descripcion, MaterialTheme.colorScheme.onBackground, MaterialTheme.typography.bodyMedium)
    }
}

@Composable
fun Personaje(name:String, color: Color, style: androidx.compose.ui.text.TextStyle){
    Text(text = name, color = color, style = style)
}