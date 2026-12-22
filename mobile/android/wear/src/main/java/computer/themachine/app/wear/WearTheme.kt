package computer.themachine.app.wear

import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.wear.compose.material3.ColorScheme
import androidx.wear.compose.material3.MaterialTheme

/**
 * Light-on-dark Wear OS Material 3 color palette from The Machine's Android dark theme (#BCCBA8 accent). Screens sit
 * on pure black, as Wear OS asks of every app screen and tile.
 */
object WearColors {
    val Background = Color(0xFF000000)
    val Surface = Color(0xFF1E2226)
    val SurfaceRaised = Color(0xFF272C31)
    val Primary = Color(0xFFBCCBA8)
    val OnPrimary = Color(0xFF131518)
    val OnSurface = Color(0xFFEEF1EC)
    val OnSurfaceDim = Color(0xFFA5AEA7)
    val RecordRed = Color(0xFFE06C65)
    val OnRecordRed = Color(0xFF1C0C0B)
    val OfflineAmber = Color(0xFFE5B869)
}

private val MachineWearColorScheme = ColorScheme(
    primary = WearColors.Primary,
    primaryDim = Color(0xFF9EB08A),
    primaryContainer = Color(0xFF2E3827),
    onPrimary = WearColors.OnPrimary,
    onPrimaryContainer = WearColors.Primary,
    secondary = Color(0xFFA8B5A2),
    secondaryDim = Color(0xFF8C9A86),
    secondaryContainer = WearColors.SurfaceRaised,
    onSecondary = WearColors.OnPrimary,
    onSecondaryContainer = WearColors.OnSurface,
    tertiary = WearColors.OfflineAmber,
    onTertiary = WearColors.OnPrimary,
    surfaceContainerLow = WearColors.Surface,
    surfaceContainer = WearColors.Surface,
    surfaceContainerHigh = WearColors.SurfaceRaised,
    onSurface = WearColors.OnSurface,
    onSurfaceVariant = WearColors.OnSurfaceDim,
    background = WearColors.Background,
    onBackground = WearColors.OnSurface,
    error = WearColors.RecordRed,
    onError = WearColors.OnRecordRed,
    errorContainer = Color(0xFF47201E),
    onErrorContainer = Color(0xFFFFD6D3),
    outline = Color(0xFF3E454A),
    outlineVariant = Color(0xFF2B3035),
)

@Composable
fun MachineWearTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = MachineWearColorScheme,
        content = content,
    )
}
