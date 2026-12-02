package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Handle one connection for the TCP echo listener in {@link Main}.
 * Pass the accepted socket to {@link #ServerThread(Socket)} and call the
 * inherited {@link #start()} to run the session in its own thread. The
 * worker owns the socket, echoes input lines until the client sends
 * lowercase {@code exit}, and attempts to close the socket when the session
 * ends. See {@link #run()} for how peer EOF affects the echo loop.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Take responsibility for the lifetime of the accepted socket.
     *
     * @param socket connected client socket
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echo each input line. Send lowercase {@code exit} to end the session
     * without a reply. Other casings depend on the JVM's default locale.
     * Reaching EOF alone leaves the loop attempting to echo literal {@code null}.
     *
     * Stream setup and read exceptions are logged. {@link PrintWriter}
     * records write failures internally and the worker never checks them.
     * The {@code finally} block attempts to close the socket.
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
