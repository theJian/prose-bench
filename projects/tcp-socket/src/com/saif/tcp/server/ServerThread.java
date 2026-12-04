package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Handle one connection to the TCP echo server. Each request and reply is a line
 * of text. The worker echoes the original line unless it reads a line that
 * lowercases to {@code exit}, which ends the session without a reply.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /** Take ownership of an accepted socket and close it when the worker exits. */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /** Read and echo lines on the assigned connection, closing the socket on return. */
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
                // At end of stream, `readLine()` keeps returning `null`, so this
                // loop keeps passing `null` to `println()`.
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
