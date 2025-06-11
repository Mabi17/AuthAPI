package com.example.ejemplo3tarjetaidgs904.screens

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.unit.dp

@Composable
fun ImagenHeroe(imagenHeroe:String){
    val context = LocalContext.current
    val ImageResId = remember(imagenHeroe) {
        context.resources.getIdentifier(imagenHeroe.lowercase(),
            "drawable", context.packageName)
    }
    Image(
        painterResource(id=ImageResId),
        contentDescription = imagenHeroe,
        modifier = Modifier
            .padding(16.dp)
            .size(100.dp)
            .clip(CircleShape)
            .background(MaterialTheme.colorScheme.primary)
    )
}