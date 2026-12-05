package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/** Handles the echo protocol for one client connection. */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker for an accepted connection. Call {@link #start()} to
     * begin reading from the client on a separate thread.
     *
     * @param socket connected client socket that this worker will close
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each received line with a line terminator. A line equal to
     * {@code exit} (ignoring case) ends the loop without a reply.
     * The worker closes the socket when the loop ends or an I/O error occurs.
     */
    @Override
    public void run() {
        try {
            System.out.println("Client Connected");

            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);

            while (true) {
                String inputString = input.readLine();
                if (inputString != null && inputString.toLowerCase().equals("exit")) {
                    break;
                }
                // At end of stream, readLine() returns null. This loop continues
                // and println(String) writes the literal text "null".
                output.println(inputString);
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
