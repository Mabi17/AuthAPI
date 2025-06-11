package com.example.ejemplo3tarjetaidgs904.screens
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.example.ejemplo3tarjetaidgs904.PersonajesTarjeta

@Composable
fun generarRow(personaje: PersonajesTarjeta){
    Row(
        modifier = Modifier
            .background(MaterialTheme.colorScheme.background)
            .padding(8.dp)
    ) {
        ImagenHeroe(personaje.nombre)
        PersonajesTexto(personaje)
    }
}