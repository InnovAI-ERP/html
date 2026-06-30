<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: POST');
header('Access-Control-Allow-Headers: Content-Type');

// Incluir PHPMailer (Asegúrate de que el archivo vendor/autoload.php existe en el servidor)
use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\Exception;

require 'vendor/autoload.php';

try {
    // Recibir datos del contacto
    $json = file_get_contents('php://input');
    $data = json_decode($json, true);

    if (!$data) {
        throw new Exception('No se recibieron datos del formulario');
    }

    $nombre = $data['nombre'] ?? 'No especificado';
    $email = $data['email'] ?? 'No especificado';
    $telefono = $data['telefono'] ?? 'No especificado';
    $mensaje = $data['mensaje'] ?? 'Sin mensaje';

    // Crear instancia de PHPMailer
    $mail = new PHPMailer(true);

    // Configuración del servidor SMTP de Hostinger (basado en send_order.php)
    $mail->isSMTP();
    $mail->Host = 'smtp.hostinger.com';
    $mail->SMTPAuth = true;
    $mail->Username = 'admin@innovaicr.com'; 
    $mail->Password = '!nn0vA!cR1$'; // Contraseña SMTP
    $mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
    $mail->Port = 587;
    $mail->CharSet = 'UTF-8';

    // Configuración del remitente y destinatario
    $mail->setFrom('admin@innovaicr.com', 'Sitio Web INNOVAI - Contacto');
    $mail->addAddress('info@innovaicr.com', 'Administrador INNOVAI');
    
    // Responder a la dirección del cliente
    if (!empty($email) && filter_var($email, FILTER_VALIDATE_EMAIL)) {
        $mail->addReplyTo($email, $nombre);
    }

    // Asunto del email
    $mail->Subject = '📩 Nueva Consulta de Contacto: ' . $nombre;

    // Construir el cuerpo del email en HTML
    $htmlBody = '
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body { font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; margin: 0; padding: 0; }
            .container { max-width: 600px; margin: 20px auto; border: 1px solid #e0e0e0; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.05); }
            .header { background: #0a192f; color: #40e0d0; padding: 30px; text-align: center; }
            .header h1 { margin: 0; font-size: 24px; letter-spacing: 1px; }
            .content { padding: 40px; background: #ffffff; }
            .section { margin-bottom: 25px; }
            .section-title { font-weight: bold; color: #0a192f; text-transform: uppercase; font-size: 13px; margin-bottom: 8px; border-bottom: 1px solid #40e0d0; display: inline-block; }
            .data-value { font-size: 16px; color: #444; margin-top: 5px; }
            .message-box { background: #f8fafc; padding: 20px; border-radius: 8px; border-left: 4px solid #40e0d0; color: #444; font-style: italic; }
            .footer { background: #f1f5f9; text-align: center; color: #64748b; padding: 20px; font-size: 12px; border-top: 1px solid #e2e8f0; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>INNOVAI</h1>
                <p style="margin: 5px 0 0 0; color: #ffffff; opacity: 0.8;">Nueva Consulta desde la Web</p>
            </div>
            <div class="content">
                <div class="section">
                    <div class="section-title">Nombre Completo</div>
                    <div class="data-value">' . htmlspecialchars($nombre) . '</div>
                </div>

                <div class="section">
                    <div class="section-title">Correo Electrónico</div>
                    <div class="data-value">' . htmlspecialchars($email) . '</div>
                </div>

                <div class="section">
                    <div class="section-title">Teléfono</div>
                    <div class="data-value">' . htmlspecialchars($telefono) . '</div>
                </div>

                <div class="section">
                    <div class="section-title">Mensaje o Consulta</div>
                    <div class="message-box">' . nl2br(htmlspecialchars($mensaje)) . '</div>
                </div>
            </div>
            <div class="footer">
                <p><strong>INNOVAI Group CR SRL</strong></p>
                <p>Este mensaje fue enviado automáticamente desde el formulario de contacto de innovaicr.com</p>
            </div>
        </div>
    </body>
    </html>';

    $mail->isHTML(true);
    $mail->Body = $htmlBody;

    // Texto alternativo
    $textBody = "NUEVA CONSULTA DE CONTACTO - INNOVAI\n\n";
    $textBody .= "Nombre: $nombre\n";
    $textBody .= "Email: $email\n";
    $textBody .= "Teléfono: $telefono\n";
    $textBody .= "\nMensaje:\n$mensaje\n\n";
    $textBody .= "Enviado desde innovaicr.com";
    
    $mail->AltBody = $textBody;

    // Enviar email
    $mail->send();

    echo json_encode(['success' => true, 'message' => 'Mensaje enviado correctamente']);

} catch (Exception $e) {
    echo json_encode(['success' => false, 'error' => 'Error al enviar el mensaje: ' . $mail->ErrorInfo]);
}
?>
