package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Serves one connected client using a line-based echo protocol. Pass the accepted
 * socket to the constructor, then call {@link Thread#start()} to handle the session
 * on its own thread.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker that takes ownership of the client socket.
     *
     * @param socket the connected client socket returned by the listener
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each line until a line lowercased with the default locale equals
     * {@code exit}. That command ends the session without an echo. The worker
     * closes the socket on exit or when opening the streams or reading a line
     * throws an {@link IOException}. {@link PrintWriter} suppresses I/O errors
     * during echo writes, so the worker can keep reading after a failed reply.
     *
     * <p>The client should send {@code exit} before closing its output. At end of
     * input, the worker keeps attempting to write the text {@code null}.
     */
    @Override
    public void run() {
        try {
            System.out.println("Client Connected");

            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);

            while (true) {
                String line = input.readLine();
                if (line != null && line.toLowerCase().equals("exit")) {
                    break;
                }
                output.println(line);
            }
        } catch (IOException e) {
            System.out.println("Oops: " + e.getMessage());
        } finally {
            try {
                socket.close();
            } catch (IOException e) {

            }
        }

    }
}
