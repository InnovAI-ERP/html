<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST');
header('Access-Control-Allow-Headers: Content-Type');

use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\Exception;

require 'vendor/autoload.php';

try {
    $json = file_get_contents('php://input');
    $data = json_decode($json, true);

    if (!$data) {
        throw new Exception('No se recibieron datos del formulario');
    }

    // --- Quien refiere ---
    $refNombre   = $data['ref_nombre']   ?? 'No especificado';
    $refEmail    = $data['ref_email']    ?? 'No especificado';
    $refTelefono = $data['ref_telefono'] ?? 'No especificado';
    $refRelacion = $data['ref_relacion'] ?? 'No especificado';

    // --- A quien refiere ---
    $refTipo          = $data['referido_tipo']     ?? 'No especificado';
    $referidoNombre   = $data['referido_nombre']   ?? 'No especificado';
    $referidoContacto = $data['referido_contacto'] ?? '';
    $referidoEmail    = $data['referido_email']    ?? 'No especificado';
    $referidoTelefono = $data['referido_telefono'] ?? 'No especificado';
    $referidoSector   = $data['referido_sector']   ?? 'No especificado';
    $comentarios      = $data['comentarios']       ?? '';

    $mail = new PHPMailer(true);

    $mail->isSMTP();
    $mail->Host       = 'smtp.hostinger.com';
    $mail->SMTPAuth   = true;
    $mail->Username   = 'admin@innovaicr.com';
    $mail->Password   = '!nn0vA!cR1$';
    $mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
    $mail->Port       = 587;
    $mail->CharSet    = 'UTF-8';

    $mail->setFrom('admin@innovaicr.com', 'Programa Referidos INNOVAI');
    $mail->addAddress('admin@innovaicr.com', 'Administrador INNOVAI');

    if (!empty($refEmail) && filter_var($refEmail, FILTER_VALIDATE_EMAIL)) {
        $mail->addReplyTo($refEmail, $refNombre);
    }

    $mail->Subject = '🤝 Nuevo Referido: ' . $referidoNombre . ' (referido por ' . $refNombre . ')';

    $contactoRow = !empty($referidoContacto)
        ? '<div class="section"><div class="section-title">Persona de Contacto</div><div class="data-value">' . htmlspecialchars($referidoContacto) . '</div></div>'
        : '';

    $comentariosRow = !empty($comentarios)
        ? '<div class="section"><div class="section-title">Comentarios Adicionales</div><div class="message-box">' . nl2br(htmlspecialchars($comentarios)) . '</div></div>'
        : '';

    $htmlBody = '
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body { font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; margin: 0; padding: 0; }
            .container { max-width: 640px; margin: 20px auto; border: 1px solid #e0e0e0; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.08); }
            .header { background: linear-gradient(135deg, #0A0E17 0%, #1a1f35 100%); color: #ffffff; padding: 36px 40px; text-align: center; }
            .header-logo { font-size: 28px; font-weight: 900; letter-spacing: 4px; color: #ffffff; margin: 0; }
            .header-sub { color: rgba(255,255,255,0.7); margin: 8px 0 0 0; font-size: 14px; }
            .badge { display: inline-block; background: rgba(53,86,246,0.15); border: 1px solid rgba(53,86,246,0.3); color: #6b8afc; padding: 4px 16px; border-radius: 9999px; font-size: 12px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; margin-top: 16px; }
            .block { padding: 28px 40px; background: #ffffff; }
            .block-title { font-weight: 800; color: #0A0E17; font-size: 11px; letter-spacing: 3px; text-transform: uppercase; margin-bottom: 18px; padding-bottom: 10px; border-bottom: 2px solid #3556F6; display: inline-block; }
            .section { margin-bottom: 18px; }
            .section-title { font-weight: 700; color: #6b7280; text-transform: uppercase; font-size: 10px; letter-spacing: 2px; margin-bottom: 5px; }
            .data-value { font-size: 15px; color: #0A0E17; }
            .message-box { background: #f8fafc; padding: 16px 20px; border-radius: 8px; border-left: 4px solid #3556F6; color: #444; font-style: italic; }
            .divider { height: 1px; background: #f1f5f9; margin: 0; }
            .footer { background: #f8fafc; text-align: center; color: #9ca3af; padding: 20px; font-size: 12px; }
            .tag { display: inline-block; background: #eef2ff; color: #3556F6; padding: 3px 12px; border-radius: 9999px; font-size: 12px; font-weight: 600; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <p class="header-logo">INNOVAI</p>
                <p class="header-sub">Notificación de Nuevo Referido</p>
                <div class="badge">🤝 Programa Referidos</div>
            </div>

            <div class="block">
                <div class="block-title">👤 Quien Refiere</div>
                <div class="section">
                    <div class="section-title">Nombre Completo</div>
                    <div class="data-value">' . htmlspecialchars($refNombre) . '</div>
                </div>
                <div class="section">
                    <div class="section-title">Correo Electrónico</div>
                    <div class="data-value">' . htmlspecialchars($refEmail) . '</div>
                </div>
                <div class="section">
                    <div class="section-title">Teléfono</div>
                    <div class="data-value">' . htmlspecialchars($refTelefono) . '</div>
                </div>
                <div class="section">
                    <div class="section-title">Relación con INNOVAI</div>
                    <div class="data-value"><span class="tag">' . htmlspecialchars($refRelacion) . '</span></div>
                </div>
            </div>

            <div class="divider"></div>

            <div class="block">
                <div class="block-title">🎯 Persona/Empresa Referida</div>
                <div class="section">
                    <div class="section-title">Tipo</div>
                    <div class="data-value"><span class="tag">' . htmlspecialchars($refTipo) . '</span></div>
                </div>
                <div class="section">
                    <div class="section-title">Nombre / Razón Social</div>
                    <div class="data-value">' . htmlspecialchars($referidoNombre) . '</div>
                </div>
                ' . $contactoRow . '
                <div class="section">
                    <div class="section-title">Correo Electrónico</div>
                    <div class="data-value">' . htmlspecialchars($referidoEmail) . '</div>
                </div>
                <div class="section">
                    <div class="section-title">Teléfono</div>
                    <div class="data-value">' . htmlspecialchars($referidoTelefono) . '</div>
                </div>
                <div class="section">
                    <div class="section-title">Sector / Industria</div>
                    <div class="data-value">' . htmlspecialchars($referidoSector) . '</div>
                </div>
                ' . $comentariosRow . '
            </div>

            <div class="footer">
                <p><strong>INNOVAI Group CR SRL</strong></p>
                <p>Referido recibido desde el Programa de Referidos de innovaicr.com</p>
            </div>
        </div>
    </body>
    </html>';

    $mail->isHTML(true);
    $mail->Body = $htmlBody;

    $textBody  = "NUEVO REFERIDO — PROGRAMA INNOVAI\n\n";
    $textBody .= "=== QUIEN REFIERE ===\n";
    $textBody .= "Nombre: $refNombre\n";
    $textBody .= "Email: $refEmail\n";
    $textBody .= "Teléfono: $refTelefono\n";
    $textBody .= "Relación: $refRelacion\n\n";
    $textBody .= "=== PERSONA/EMPRESA REFERIDA ===\n";
    $textBody .= "Tipo: $refTipo\n";
    $textBody .= "Nombre: $referidoNombre\n";
    if (!empty($referidoContacto)) $textBody .= "Contacto: $referidoContacto\n";
    $textBody .= "Email: $referidoEmail\n";
    $textBody .= "Teléfono: $referidoTelefono\n";
    $textBody .= "Sector: $referidoSector\n";
    if (!empty($comentarios)) $textBody .= "\nComentarios:\n$comentarios\n";
    $textBody .= "\nEnviado desde innovaicr.com — Programa de Referidos";

    $mail->AltBody = $textBody;
    $mail->send();

    echo json_encode(['success' => true, 'message' => 'Referido enviado correctamente']);

} catch (Exception $e) {
    echo json_encode(['success' => false, 'error' => 'Error al enviar: ' . ($mail->ErrorInfo ?? $e->getMessage())]);
}
?>
